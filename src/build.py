#!/usr/bin/env python3
"""Build demo.html (fully self-contained, used for hosting and offline) from demo.src.html."""
import base64, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def data_uri(f):
    ext = f.rsplit('.', 1)[-1].lower()
    mime = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'svg': 'image/svg+xml'}[ext]
    return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(HERE, f), 'rb').read()).decode()
src = open(os.path.join(HERE, 'demo.src.html')).read()
src = src.replace('__FAVICON__', data_uri('favicon.png'))
cache = {}
src = re.sub(r'__MEDIA:([^_]+?)__', lambda m: cache.setdefault(m.group(1), data_uri(m.group(1))), src)
open(os.path.join(HERE, 'demo.html'), 'w').write(src)
off = src.replace("a.download = 'claude-demo.html'", "a.download = 'claude-demo-offline.html'")
open(os.path.join(HERE, 'offline.html'), 'w').write(off)
print(f'demo.html {len(src)//1024} KB')
