import base64,json,pathlib as P
r=lambda f:P.Path(f).read_text();n='/home/claude/g/node_modules/';b=lambda p:base64.b64encode(P.Path(p).read_bytes()).decode()
f=lambda fam,w,p:f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b(n+p)}) format("woff2")}}'
fo=f('Newsreader',700,'@fontsource/newsreader/files/newsreader-latin-700-normal.woff2')+f('Libre Franklin',400,'@fontsource/libre-franklin/files/libre-franklin-latin-400-normal.woff2')+f('Libre Franklin','600 700','@fontsource/libre-franklin/files/libre-franklin-latin-600-normal.woff2')
h='<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Il mondo in guerra nel 2026 | QN Radar</title><style>'+fo+r('src/style.css')+'</style></head><body>'+r('src/body.html')
for s in ['/home/claude/mg/d3s.min.js',n+'topojson-client/dist/topojson-client.min.js']:h+='<script>'+r(s)+'</script>'
sat={k:'data:image/webp;base64,'+b(f'jpg2/{k}.webp') for k in json.loads(r('viste.json'))}
h+='<script>'+r('/home/claude/tex/three-0.160.0/package/build/three.min.js')+'</script><script>const WORLD='+r('/home/claude/mg/world.json')+';'+''.join(f'const {k}="data:image/webp;base64,{b("jpg2/"+v)}";' for k,v in [('DAY','_day.webp'),('NIGHT','_night.webp'),('TOPO','_topo.webp')])+'const SAT='+json.dumps(sat)+',GEO='+r('src/geo.json')+';'+r('src/flags.js')+r('src/volti.js')+r('../at/src/icons.js')+';const ico=k=>`<svg viewBox="-4 -14 206 108" aria-hidden="true">${ICO[k]}</svg>`;'+r('src/data.js')+r('src/paesi.js')+r('src/gl.js')+r('src/main.js')+'</script></body></html>'
P.Path('out/Guerre-2026-mappamondo.html').write_text(h);print(round(len(h)/1e6,2),'MB')
