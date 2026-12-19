"""Create an isolated local guide-check page; clipboard access is stubbed."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parent
html = (base.parent / 'team-guide.html').read_text()
html = html.replace('<head>', '<head><script>window.guideErrors=[];window.addEventListener("error",e=>window.guideErrors.push(e.message));</script>')
checks = (base / 'team-guide-checks.js').read_text()
Path(sys.argv[1]).write_text(html.replace('</body>', '<script>' + checks + '</script></body>'))
