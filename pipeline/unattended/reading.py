"""Page-wise poppler/OCR with durable checkpoints and honest completeness."""
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time
from .state import LimitReached, stable_id
from ..document_quality import completeness, content_doctype
from ..classify13 import classify, mech_of, SUBSTANTIVE

VERSION = 'unattended-v2'


def execute(args, timeout=120):
    result = subprocess.run(args, capture_output=True, timeout=timeout, check=True)
    return result.stdout.decode('utf-8', 'replace')


def read_document(state, document, pdf, deadline, execute=execute, clock=time.time, checkpoint=lambda: None):
    info = execute(['pdfinfo', str(pdf)], timeout=30)
    match = re.search(r'^Pages:\s+(\d+)', info, re.M)
    if not match or int(match[1]) < 1:
        raise ValueError('PDF page count unavailable')
    count = int(match[1])
    if count > 2000:
        raise ValueError('document exceeds reviewed 2000-page safety limit')
    with state.db:
        state.db.execute('UPDATE documents SET pages=? WHERE id=?', (count, document['id']))
    for n in range(1, count+1):
        previous = state.db.execute('SELECT payload FROM pages WHERE document=? AND page=?',
                                    (document['id'], n)).fetchone()
        if previous and json.loads(previous[0]).get('status') == 'READ':
            continue
        if clock()+180 >= deadline:
            raise LimitReached('checkpointed before page deadline')
        row = {'page': n, 'status': 'OCR_FAILED', 'method': 'text', 'text': ''}
        try:
            text = execute(['pdftotext', '-f', str(n), '-l', str(n), str(pdf), '-'], timeout=60)
            if not text.strip():
                row['method'] = 'ocr'
                with tempfile.TemporaryDirectory() as tmp:
                    prefix = str(Path(tmp)/'page')
                    execute(['pdftoppm', '-f', str(n), '-l', str(n), '-singlefile', '-r', '150',
                             '-png', str(pdf), prefix], timeout=60)
                    text = execute(['tesseract', prefix+'.png', 'stdout', '--psm', '6'], timeout=60)
            row.update(text=text, status='READ' if text.strip() else 'OCR_FAILED')
        except (subprocess.SubprocessError, OSError):
            row['error'] = 'text_or_ocr_failed'
        with state.db:
            state.db.execute('INSERT OR REPLACE INTO pages VALUES (?,?,?)',
                             (document['id'], n, json.dumps(row)))
        checkpoint()
    pages = {r['page']: json.loads(r['payload']) for r in state.db.execute(
        'SELECT * FROM pages WHERE document=?', (document['id'],))}
    status = completeness(count, pages)
    text = '\n'.join(pages[n]['text'] for n in range(1, count+1))
    dtype, court, carrier = content_doctype(text)
    props = []
    seen = set()
    for n in range(1, count+1):
        if pages[n]['status'] != 'READ':
            continue
        for sentence in re.split(r'(?<=[.!?])\s+', pages[n]['text'].replace('\n', ' ')):
            sentence = sentence.strip()
            if not 25 < len(sentence) < 1000:
                continue
            kind = classify(sentence, doc_is_court=court, doc_is_carrier=carrier)
            if dtype == 'PLEADING' and kind in {'CARRIER_STATEMENT','COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME'}:
                kind = 'POLICYHOLDER_ALLEGATION'
            if kind not in SUBSTANTIVE:
                continue
            if (n, sentence) in seen:
                continue
            seen.add((n, sentence))
            props.append({'proposition_id': stable_id('CE-PROP-v2', document['id'], n, sentence, VERSION),
                          'case_id': stable_id('CE-CASE-v2', document['docket']), 'document_id': document['id'],
                          'source_page': n, 'source_document_ref': {'dataset_version': VERSION, 'document_id': document['id'], 'sha256': document['sha']}, 'statement_type': kind, 'factual_or_technical_statement': sentence,
                          'supporting_passage': sentence, 'relevant_damage_mechanism': mech_of(sentence, ''),
                          'verification_status': 'SOURCE_EXTRACTED', 'content_document_type': dtype,
                          'evidentiary_limitations': 'automated classification; not expert-verified',
                          'extractor_version': VERSION})
    return {'document_id': document['id'], 'processing_status': status, 'num_pages': count,
            'pages_read': sum(p['status']=='READ' for p in pages.values()),
            'failed_pages': [n for n,p in pages.items() if p['status']!='READ'],
            'content_document_type': dtype, 'propositions': props}
