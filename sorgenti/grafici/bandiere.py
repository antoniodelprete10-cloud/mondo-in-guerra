import json,base64,io,pathlib as P
from playwright.sync_api import sync_playwright as S
from PIL import Image
from guerre import GG
F='/home/claude/tex/fi/package/flags/4x3/';FL=json.loads(open('/home/claude/at/src/flags.js').read()[len('const FL='):].rstrip().rstrip(';'))
DA=json.load(open('src/dati.json'));need={p['c'] for p in DA['P']};h={g['f'] for g in GG};out={}
KR='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480"><path fill="#d0121b" d="M0 0h640v480H0z"/><path fill="#ffd200" d="M190 330h260v28H190zM215 300h210v30H215zM235 300V225l22-35 22 35v75zM293 300V175l27-50 27 50v125zM361 300v-75l22-35 22 35v75z"/></svg>'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':320,'height':240})
    for k in sorted(need|h):
        big=k in h
        if k in FL and k in('su','sy80','far','za28','iq80','yu92','nato'):im=Image.open(io.BytesIO(base64.b64decode(FL[k].split(',')[1])))
        else:
            sv=KR.encode() if k=='kr_' else P.Path(F+k+'.svg').read_bytes()
            g.set_content('<style>*{margin:0}img{width:320px;height:240px;display:block}</style><img src="data:image/svg+xml;base64,'+base64.b64encode(sv).decode()+'">');g.wait_for_timeout(25);im=Image.open(io.BytesIO(g.screenshot()))
        im=im.convert('RGB').resize((160,120) if big else (72,54),Image.LANCZOS);u=io.BytesIO();im.save(u,'WEBP',quality=86,method=6);out[k]='data:image/webp;base64,'+base64.b64encode(u.getvalue()).decode()
P.Path('src/fl.js').write_text('const FL='+json.dumps(out)+';');print(len(out),len(json.dumps(out)))
