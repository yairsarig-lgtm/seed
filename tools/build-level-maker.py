"""Inject game-assets/catalog.json into level-maker.html (between the ASSETS markers)."""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cat = json.loads((root/'game-assets/catalog.json').read_text())
page = (root/'level-maker.html').read_text()
js = 'const ASSETS=' + json.dumps(cat['assets'], ensure_ascii=False).replace('<', '\\u003c') + ';'
page, n = re.subn(r'/\*ASSETS\*/.*?/\*/ASSETS\*/', '/*ASSETS*/' + js.replace('\\', '\\\\') + '/*/ASSETS*/', page, flags=re.S)
assert n == 1, 'ASSETS markers not found'
(root/'level-maker.html').write_text(page)
print('assets:', [a['id'] for a in cat['assets']])
