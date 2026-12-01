"""Builds index-offline.html from index.html by embedding React, ReactDOM, htm and the fonts.
Run from anywhere:  python tools/build-offline.py   (needs internet once)"""
import re, base64, os, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36'}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()

s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# 1. replace the three CDN <script> tags with the library code itself
def inline(m):
    code = get(m.group(1)).decode('utf-8')
    assert '</script' not in code
    return '<script>' + code + '</script>'
s, n = re.subn(r'<script defer src="(https://[^"]+)"[^>]*></script>', inline, s)
assert n == 3, 'expected 3 library script tags'

# 2. embed the Latin part of both fonts as base64
FONT = 'https://fonts.googleapis.com/css2?family=Fredoka:wght@400..600&family=Lilita+One&display=swap'
faces = []
for m in re.finditer(r'/\* (\S+) \*/\s*(@font-face \{.*?\})', get(FONT).decode('utf-8'), re.S):
    if m.group(1) == 'latin':
        face = m.group(2)
        data = base64.b64encode(get(re.search(r'url\((https://[^)]+)\)', face).group(1))).decode()
        faces.append(re.sub(r'url\([^)]+\)', 'url(data:font/woff2;base64,' + data + ')', face))
assert len(faces) == 2, 'expected 2 font files'
s = re.sub(r'<link rel="preconnect"[^>]*>\s*', '', s)
s = re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\s*<noscript>.*?</noscript>', '', s, flags=re.S)
s = s.replace('<style>', '<style>\n' + '\n'.join(faces) + '\n', 1)
s = s.replace('<title>QuizMaster |', '<title>QuizMaster (offline) |', 1)

out = os.path.join(ROOT, 'index-offline.html')
open(out, 'w', encoding='utf-8', newline='\n').write(s)
print('Wrote', out, len(s), 'bytes')
