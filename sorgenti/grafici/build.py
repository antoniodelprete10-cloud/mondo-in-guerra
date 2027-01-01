import base64,json,pathlib as P
from guerre import GG
r=lambda f:P.Path(f).read_text();n='/home/claude/g/node_modules/';b=lambda p:base64.b64encode(P.Path(p).read_bytes()).decode()
f=lambda fam,w,p:f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b(n+p)}) format("woff2")}}'
fo=f('Newsreader',700,'@fontsource/newsreader/files/newsreader-latin-700-normal.woff2')+f('Libre Franklin',400,'@fontsource/libre-franklin/files/libre-franklin-latin-400-normal.woff2')+f('Libre Franklin','600 700','@fontsource/libre-franklin/files/libre-franklin-latin-600-normal.woff2')
FL=json.loads(r('src/fl.js')[len('const FL='):-1]);DA=json.loads(r('src/dati.json'))
def pag(nome,tit,sez):
    d={k:DA[k] for k in DA if (k=='V' and 'v' in sez) or (k=='P' and 'p' in sez) or (k=='R' and 'd' in sez)}
    us=({p['c'] for p in DA['P']} if 'p' in sez else set())|({g['f'] for g in GG} if 'd' in sez else set())
    h='<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+tit+'</title><style>'+fo+r('src/style.css')+'</style></head><body><main id="radar">'+''.join(r(f'src/{s}.html') for s in sez)+'</main>'
    if 'd' in sez:h+='<script>'+r(n+'d3/dist/d3.min.js')+'</script>'
    h+='<script>const FL='+json.dumps({k:v for k,v in FL.items() if k in us})+',DATI='+json.dumps(d,ensure_ascii=False)+',GUE='+json.dumps(GG if 'd' in sez else [],ensure_ascii=False)+';'+r('src/base.js')+''.join(r(f'src/{s}.js') for s in sez)+'</script></body></html>'
    P.Path('out/'+nome).write_text(h);print(nome,round(len(h)/1e6,2),'MB')
pag('Vittime-delle-guerre.html','Dieci milioni di morti in ottant\'anni | QN Radar','v');pag('Paesi-in-guerra.html','In guerra quasi da sempre | QN Radar','p');pag('Chi-comincia-le-guerre.html','Chi ha cominciato le guerre | QN Radar','d');pag('tre.html','Guerre, tre grafici Radar','vpd')
