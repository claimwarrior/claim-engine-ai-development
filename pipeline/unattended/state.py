"""Transactional checkpoints and conservative rolling request/byte accounting."""
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import time


def stable_id(kind, *parts):
    raw = json.dumps(parts, ensure_ascii=False, separators=(',', ':')).encode()
    return kind + '-' + hashlib.sha256(raw).hexdigest()[:24]


def atomic_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    with tmp.open('w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    fd = os.open(path.parent, os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


@contextlib.contextmanager
def single_worker(path):
    with open(path, 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


class LimitReached(Exception):
    pass


class State:
    def __init__(self, path, clock=time.time):
        self.path, self.clock = Path(path), clock
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, uri=True)
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('PRAGMA synchronous=FULL')
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS requests (at REAL NOT NULL);
        CREATE TABLE IF NOT EXISTS downloads (at REAL NOT NULL, bytes INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS candidates (id TEXT PRIMARY KEY, payload TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'pending', error TEXT);
        CREATE TABLE IF NOT EXISTS documents (id TEXT PRIMARY KEY, docket TEXT NOT NULL,
          url TEXT NOT NULL, payload TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
          sha TEXT, pages INTEGER, error TEXT);
        CREATE TABLE IF NOT EXISTS pages (document TEXT, page INTEGER, payload TEXT NOT NULL,
          PRIMARY KEY(document,page));
        CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, started REAL, finished REAL,
          status TEXT, payload TEXT);
        ''')

    def close(self):
        self.db.close()

    def request_delay(self, limits):
        now=self.clock(); delay=0
        for window,limit in zip((60,3600,86400),limits):
            rows=self.db.execute('SELECT at FROM requests WHERE at>? ORDER BY at',(now-window,)).fetchall()
            if limit < 1: raise LimitReached('zero request allowance')
            if len(rows)>=limit:
                delay=max(delay,rows[len(rows)-limit][0]+window-now+0.01)
        return delay

    def reserve_request(self, limits=(4, 40, 100)):
        now = self.clock()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            for window, limit in zip((60, 3600, 86400), limits):
                n = self.db.execute('SELECT count(*) FROM requests WHERE at>?', (now-window,)).fetchone()[0]
                if limit < 1 or n >= limit:
                    raise LimitReached('request rolling window exhausted')
            self.db.execute('INSERT INTO requests VALUES (?)', (now,))

    def reserve_download(self, maximum, limit):
        """Reserve maximum size before download; failed attempts consume reservation."""
        now = self.clock()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            used = self.db.execute('SELECT coalesce(sum(bytes),0) FROM downloads WHERE at>?', (now-86400,)).fetchone()[0]
            if used + maximum > limit:
                raise LimitReached('download byte allowance exhausted')
            self.db.execute('INSERT INTO downloads VALUES (?,?)', (now, maximum))

    def seed(self, candidates):
        with self.db:
            for c in candidates:
                if c.get('recap_resolvable') and c.get('docket_id'):
                    self.db.execute('INSERT OR IGNORE INTO candidates(id,payload) VALUES (?,?)',
                                    (str(c['docket_id']), json.dumps(c)))

    def setting(self, key, default=None):
        row = self.db.execute('SELECT value FROM settings WHERE key=?', (key,)).fetchone()
        return json.loads(row[0]) if row else default

    def put_setting(self, key, value):
        with self.db:
            self.db.execute('INSERT OR REPLACE INTO settings VALUES (?,?)', (key, json.dumps(value)))

    def backup(self, path):
        """SQLite backup includes committed WAL contents; atomic replacement of backup."""
        path = Path(path)
        tmp = path.with_suffix('.tmp')
        target = sqlite3.connect(tmp)
        try:
            self.db.backup(target)
        finally:
            target.close()
        with tmp.open('rb') as f:
            os.fsync(f.fileno())
        os.replace(tmp, path)
