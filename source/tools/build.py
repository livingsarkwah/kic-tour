"""Rebuild everything. python tools/build.py [draft|final|site]
draft: quick light (about 1-2 min), for checking a change   final: clean light (about 10 min)   site: only repackage the website"""
import subprocess,sys,shutil
from pathlib import Path
R=Path(__file__).resolve().parent.parent;mode=sys.argv[1] if len(sys.argv)>1 else 'draft'
run=lambda *a:subprocess.run([str(x) for x in a],check=True)
if mode in('draft','final'):
    b=R/'build'/'bake';c=R/'build'/'bake.c'
    if not b.exists() or b.stat().st_mtime<c.stat().st_mtime:
        cc=shutil.which('gcc') or shutil.which('clang') or sys.exit('Install a C compiler first: see README.md')
        run(cc,'-O3','-march=native','-ffast-math','-o',b,c,'-lm','-lpthread')
    run(sys.executable,R/'build'/'export.py',49 if mode=='draft' else 324);run(sys.executable,R/'tools'/'pack.py')
run(sys.executable,R/'tools'/'site.py');print('Website ready in site/kic-tour/public')
