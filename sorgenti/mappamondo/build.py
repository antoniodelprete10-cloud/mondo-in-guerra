import base64,json,pathlib as P
r=lambda f:P.Path(f).read_text();n='/home/claude/g/node_modules/';b=lambda p:base64.b64encode(P.Path(p).read_bytes()).decode()
f=lambda fam,w,p:f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b(n+p)}) format("woff2")}}'
fo=f('Newsreader',700,'@fontsource/newsreader/files/newsreader-latin-700-normal.woff2')+f('Libre Franklin',400,'@fontsource/libre-franklin/files/libre-franklin-latin-400-normal.woff2')+f('Libre Franklin','600 700','@fontsource/libre-franklin/files/libre-franklin-latin-600-normal.woff2')
h='<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Il mondo in guerra nel 2026 | QN Radar</title><style>'+fo+r('src/style.css')+'</style></head><body>'+r('src/body.html')
for s in ['d3/dist/d3.min.js','topojson-client/dist/topojson-client.min.js']:h+='<script>'+r(n+s)+'</script>'
sat={k:'data:image/webp;base64,'+b(f'jpg/{k}.webp') for k in json.loads(r('viste.json'))}
h+='<script>'+r('/home/claude/tex/three-0.160.0/package/build/three.min.js')+'</script><script>const WORLD='+r(n+'world-atlas/countries-50m.json')+';'+''.join(f'const {k}="data:image/jpeg;base64,{b("../og/src/"+v)}";' for k,v in [('DAY','day.jpg'),('NIGHT','night.jpg'),('TOPO','topo.jpg')])+'const SAT='+json.dumps(sat)+',GEO='+r('src/geo.json')+';'+r('src/flags.js')+r('src/volti.js')+r('../at/src/icons.js')+';const ico=k=>`<svg viewBox="-4 -14 206 108" aria-hidden="true">${ICO[k]}</svg>`;'+r('src/data.js')+r('src/paesi.js')+r('src/gl.js')+r('src/main.js')+'</script></body></html>'
P.Path('out/Guerre-2026-mappamondo.html').write_text(h);print(round(len(h)/1e6,2),'MB')
