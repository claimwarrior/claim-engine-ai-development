"""Build pinned review artifacts locally, outside the repository. Never uploads or deploys."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile


def build(output):
    repo=Path(__file__).resolve().parents[1]
    output=Path(output).resolve()
    if output.is_relative_to(repo): raise ValueError('artifact output must be outside repository')
    output.mkdir(parents=True,exist_ok=True)
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
    if subprocess.run(['git','diff','--quiet','HEAD'],cwd=repo).returncode:
        raise ValueError('commit reviewed tracked edits before packaging')
    archive=output/'claim-engine-release.tar'
    subprocess.run(['git','archive','--format=tar','--output',str(archive),commit],cwd=repo,check=True)
    controller=output/'controller.zip'
    # Pin controller bytes to the same commit, even if an untracked file changes on disk.
    code=subprocess.check_output(['git','show',commit+':deployment/controller.py'],cwd=repo)
    with zipfile.ZipFile(controller,'w',compression=zipfile.ZIP_DEFLATED) as z:
        entry=zipfile.ZipInfo('controller.py',(2026,1,1,0,0,0)); z.writestr(entry,code)
    manifest={'git_commit':commit,'files':{}}
    for path in (archive,controller):
        with path.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
        manifest['files'][path.name]={'sha256':digest,'bytes':path.stat().st_size}
    (output/'artifact-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    return manifest

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--output',required=True)
    print(json.dumps(build(ap.parse_args().output),indent=2))
