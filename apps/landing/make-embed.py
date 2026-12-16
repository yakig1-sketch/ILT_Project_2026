#!/usr/bin/env python3
"""Builds one self-contained HTML file of the landing page, for an Embed block on Google Sites.

The page's stylesheet, script, photo and sponsor logos go inside the file, and the links point to the beta
at https://beta.ilt.network (Cloudflare Access still asks for the email code). Links open in a new tab:
Google Sites shows an embed inside a frame, where the beta cannot open.
Usage: python3 apps/landing/make-embed.py [output.html]
"""
import base64, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
BASE = 'https://beta.ilt.network'
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE / 'ilt-landing-embed.html')

def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode((HERE / path).read_bytes()).decode()

html = (HERE / 'index.html').read_text(encoding='utf-8')
css = (HERE / 'landing.css').read_text(encoding='utf-8')
js = (HERE / 'landing.js').read_text(encoding='utf-8')

# The beta's links, absolute.
for path in ['/cockpit/admin', '/cockpit/', '/analyst/', '/tablet/']:
    html = html.replace(f'href="{path}"', f'href="{BASE}{path}"')
html = html.replace('href="/cockpit/help/en/index.html"', f'href="{BASE}/cockpit/help/en/index.html"')
js = js.replace("'/cockpit/help/' + t.guides", f"'{BASE}/cockpit/help/' + t.guides")
js = js.replace("'legal/eula' + t.legal", f"'{BASE}/legal/eula' + t.legal").replace("'legal/privacy' + t.legal", f"'{BASE}/legal/privacy' + t.legal").replace("'legal/accessibility' + t.legal", f"'{BASE}/legal/accessibility' + t.legal")
html = html.replace('href="legal/', f'href="{BASE}/legal/')
# The brand link stays on the page; every other link opens in a new tab.
html = html.replace('<a class="brand" href="./"', '<a class="brand" href="#" target="_self"')
html = html.replace('<link rel="stylesheet"', '<base target="_blank">\n  <link rel="stylesheet"', 1)
# Pictures inside the file.
html = html.replace('src="child-writing.jpg"', f'src="{data_uri("child-writing.jpg", "image/jpeg")}"')
for name in ['wacom', 'wondernet']:
    js = js.replace(f"logo: 'sponsors/{name}.png'", f"logo: '{data_uri(f'sponsors/{name}.png', 'image/png')}'")
# Stylesheet and script inline.
html = re.sub(r'<link rel="stylesheet" href="landing\.css[^"]*">', lambda m: f'<style>\n{css}\n</style>', html)
html = re.sub(r'<script src="landing\.js[^"]*"></script>', lambda m: f'<script>\n{js}\n</script>', html)
assert 'landing.css' not in html and 'landing.js' not in html and 'sponsors/' not in html and 'href="/' not in html
out.write_text(html, encoding='utf-8')
print(f'{out} ({out.stat().st_size // 1024} KB)')
