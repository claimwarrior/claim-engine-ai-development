"""Legacy acquisition entrypoint retired: use the explicitly enabled transactional worker.

Old token-file positional arguments are deliberately rejected. See deployment/README.md.
Importing this module never reads a token or starts acquisition.
"""
if __name__ == '__main__':
    raise SystemExit('Legacy acquisition disabled. Review deployment/README.md and use python -m pipeline.unattended.worker.')
