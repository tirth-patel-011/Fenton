import base64, re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
mime = {'.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2'}
def uri(rel):
    f = src / rel
    return f"data:{mime[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()
def inline_assets(text):
    return re.sub(r'assets/[A-Za-z0-9_./-]+\.(?:png|jpg|svg|woff2)', lambda m: uri(m.group(0)), text)
html = (src/'index.html').read_text()
css = inline_assets((src/'styles.css').read_text())
js = inline_assets((src/'app.js').read_text())
assert '</script' not in js and '</style' not in css
html = html.replace('<link rel="stylesheet" href="styles.css">', '<style>\n' + css + '\n</style>')
html = html.replace('<script src="app.js"></script>', '<script>\n' + js + '\n</script>')
html = inline_assets(html)
assert 'assets/' not in re.sub(r'data:[^"\')]+', '', html), 'unresolved asset path'
out.write_text(html)
print(out, round(out.stat().st_size/1024), 'KB')
