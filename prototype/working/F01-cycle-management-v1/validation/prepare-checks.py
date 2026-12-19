"""Write an isolated browser-check page to a requested temporary path."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
artifact = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else here.parent / 'prototype.html'
html = artifact.read_text()
setup = '''<meta http-equiv="Content-Security-Policy" content="font-src none; connect-src none; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<script>window.f01Errors=[];window.addEventListener('error',e=>window.f01Errors.push(e.message));</script>'''
html = html.replace('<head>', '<head>' + setup)
checks = (here / 'browser-checks.js').read_text()
ui_checks = (here / 'ui-review-checks.js').read_text()
approved_checks = (here / 'approved-rules-checks.js').read_text()
polish_checks = (here / 'polish-checks.js').read_text()
html = html.replace('</body>', '<script>' + checks + '</script><script>' + ui_checks + '</script><script>' + approved_checks + '</script><script>' + polish_checks + '</script></body>')
Path(sys.argv[1]).write_text(html)
