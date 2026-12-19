"""Build an isolated hub-check page with clipboard stubs; no live environment."""
from pathlib import Path
import sys,json
base = Path(__file__).resolve().parent
root = base.parents[2]
html = (root / 'index.html').read_text()
expected='prototype/'+json.loads((root/'prototype/current.json').read_text())['current']['path']
setup='<script>window.expectedPrototypePath='+json.dumps(expected)+';window.guideErrors=[];window.addEventListener("error",e=>window.guideErrors.push(e.message));</script>'
html=html.replace('<head>','<head>'+setup)
checks=(base/'team-guide-checks.js').read_text()
out=Path(sys.argv[1]).resolve()
out.parent.mkdir(parents=True,exist_ok=True)
for name in ['docs','prototype']:
    link=out.parent/name
    if not link.exists():link.symlink_to(root/name,target_is_directory=True)
    else:assert link.resolve()==(root/name).resolve(), 'Use an isolated check directory'
out.write_text(html.replace('</body>','<script>'+checks+'</script></body>'))
