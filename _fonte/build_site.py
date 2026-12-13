import base64, json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(D, 'template.html'), encoding='utf-8').read()
b64 = lambda f: base64.b64encode(open(os.path.join(D, f), 'rb').read()).decode()
data = json.dumps(json.load(open(os.path.join(D, 'data.json'))), ensure_ascii=False).replace('</', '<\\/')
t = t.replace('__LOGO__', b64('logo/logo.png')).replace('__INTER__', b64('fonts/inter.woff2')).replace('__OUTFIT__', b64('fonts/outfit.woff2')).replace('/*__DATA__*/', data)
open(sys.argv[1], 'w', encoding='utf-8').write(t); print('ok', len(t))
