import pandas as pd,pyreadr,json,re,collections as C,logging,io,base64,pathlib as P
import country_converter as coco
from babel import Locale
logging.disable(50)
IT=Locale('it').territories
D='/tmp/dv/';BD=pd.read_csv(D+'battle-deaths/data/state-based-conflicts.csv');RG=pd.read_csv(D+'battle-deaths/data/deaths-by-region.csv');A=pd.read_csv('/tmp/acd.csv')
gw=list(pyreadr.read_r('/home/claude/repos_ps/data/gw_states.rda').values())[0];print(gw.columns.tolist())
cc=coco.CountryConverter();codes=sorted({int(x) for c in('gwno_a','gwno_b','gwno_a_2nd','gwno_b_2nd') for x in A[c].dropna()})
iso={c:cc.convert(c,src='GWcode',to='ISO2',not_found=None) for c in codes}
iso.update({365:'RU',678:'YE',679:'YE',816:'VN',340:'RS',345:'RS',260:'DE',255:'DE',530:'ET',529:'ET',775:'MM',490:'CD',811:'KH',347:'XK',626:'SS',625:'SD'})
ext={817:('Vietnam del Sud',None),680:('Yemen del Sud',None),265:('Germania Est',None),751:('Hyderabad',None),711:('Tibet',None),315:('Cecoslovacchia',None),511:('Zanzibar',None)}
OV={'GB':'Regno Unito','CD':'Congo','CG':'Congo Brazzaville','US':'Stati Uniti','MM':'Myanmar','CI':"Costa d'Avorio",'CF':'Centrafrica','BA':'Bosnia','TW':'Taiwan','SY':'Siria','PS':'Palestina','KP':'Corea del Nord','KR':'Corea del Sud','AE':'Emirati Arabi','HK':'Hong Kong','MK':'Macedonia del Nord','TL':'Timor Est'}
nm=lambda c:ext[c][0] if c in ext else OV.get(iso[c]) or IT.get(iso[c],str(iso[c]))
bad=[c for c in codes if c not in ext and (not isinstance(iso[c],str) or len(iso[c])!=2)];print('senza iso',bad)
L=C.defaultdict(lambda:C.defaultdict(int));W=C.defaultdict(lambda:C.defaultdict(set))
def put(c,y,l,t):
    p,a=divmod(L[c][y],3)
    if l>0:p=max(p,l)
    else:a=max(a,-l)
    L[c][y]=p*3+a;W[c][y].add((l if l>0 else l/10,t))
ETI={234:'contro i gruppi palestinesi',426:'contro Hezbollah',418:'contro al Qaeda',238:'contro gli indipendentisti di Porto Rico'}
def conf(y,a,b,a2,b2,lev,typ,cid=0):
    a,b,a2,b2=map(sorted,(a,b,a2,b2));inter='interstate' in typ or(typ!='extrasystemic' and b)
    l=lev
    for c in a:put(c,y,l,('contro '+' e '.join(nm(x) for x in b)) if b else ETI[cid] if cid in ETI else 'guerra coloniale' if typ=='extrasystemic' else 'conflitto interno')
    for c in b:put(c,y,l,'contro '+' e '.join(nm(x) for x in a))
    for c in a2:
        if c not in a+b:put(c,y,-lev,('a fianco di '+nm(a[0])+' contro '+nm(b[0])) if b else 'contro al Qaeda' if cid==418 else 'truppe a sostegno di '+nm(a[0]))
    for c in b2:
        if c not in a+b:put(c,y,-lev,('a fianco di '+nm(b[0])+' contro '+nm(a[0])) if b else 'raid Nato sulla Jugoslavia' if y==1999 and a[0]==345 else 'truppe con i ribelli in '+nm(a[0]))
S=lambda s:{int(x) for x in s.dropna()}
G=C.defaultdict(list)
for (k,y),g in A.groupby(['conflict_id','year']):
    a,b=S(g.gwno_a),S(g.gwno_b);conf(int(y),a,b,S(g.gwno_a_2nd),S(g.gwno_b_2nd),int(g.intensity_level.max()),g.type_of_conflict.iloc[0],int(k))
    if g.intensity_level.max()==2:G[int(y)].append(' e '.join(nm(x) for x in sorted(a|b)[:2]) if g.type_of_conflict.iloc[0]=='interstate' else nm(min(a)) if g.type_of_conflict.iloc[0]!='extrasystemic' else nm(min(a))+' nelle colonie')
MAN={'Russia (Soviet Union)':365,'DR Congo (Zaire)':490,'Myanmar (Burma)':775,'Yemen (North Yemen)':678,'Cambodia (Kampuchea)':811,'Serbia (Yugoslavia)':340,'Zimbabwe (Rhodesia)':552,'Turkey':640,'Madagascar (Malagasy)':580}
miss=set()
def gov(s):
    o=set()
    for x in re.findall(r'Government of (.*?)(?=, Government of|$)',str(s)):
        c=MAN.get(x) or cc.convert(x,to='GWcode',not_found=None)
        if c is None or isinstance(c,(str,list)):miss.add(x);continue
        c=int(c);iso.setdefault(c,cc.convert(c,src='GWcode',to='ISO2'));o.add(c)
    return o
for r in BD[BD.year==2025].itertuples():conf(2025,gov(r.side_a),gov(r.side_b),gov(r.side_a_2nd),gov(r.side_b_2nd),2 if r.deaths_best>=1000 else 1,r.type_of_conflict,int(r.conflict_id))
print('non trovati',miss)
# indipendenza
st={}
for r in gw.itertuples():
    c=int(r.gwcode);s=int(str(r.startdate)[:4]);e=int(str(r.enddate)[:4]);st.setdefault(c,[]).append((s,e))
last=max(e for v in st.values() for _,e in v)
PA=[]
for c in L:
    if c in ext or c not in st:continue
    s=''
    for y in range(1946,2026):
        l=L[c].get(y,0);viv=any(a<=y<=(2025 if e>=last else e) for a,e in st[c]);s+=str(l) if l else('0' if viv else '.')
    PA.append(dict(c=iso[c].lower(),n=nm(c),s=s,w={y:'; '.join(t for _,t in sorted(W[c][y],key=lambda q:(-(q[0]>0),-abs(q[0]),q[1]))) for y in sorted(W[c])}))
k=lambda p,z:sum(x in z for x in p['s'])
for z in('12345678','25678','345678'):print(z,[(p['n'],k(p,z),80-p['s'].count('.')) for p in sorted(PA,key=lambda p:-k(p,z))[:18]])
print('Italia',[(p['s'],p['w']) for p in PA if p['c']=='it'])
# vittime
import openpyxl
w=openpyxl.load_workbook('/home/claude/guerre.xlsx',read_only=True)['Anno per anno'];M={int(r[0]):int(r[3]) for r in w.iter_rows(min_row=2,values_only=True) if r[0] and str(r[0]).isdigit()}
pv=RG.pivot_table(index='year',columns='violence_type',values='deaths_best',aggfunc='sum')
ENM={'Gaza':'Gaza (Israele contro Hamas)','Eritrea, Ethiopia':'Eritrea ed Etiopia','Russia (Soviet Union), Ukraine':'Russia e Ucraina'}
def loc(s):
    if s in ENM:return ENM[s]
    q=[]
    for x in s.split(', '):
        c=MAN.get(x) or cc.convert(x,to='GWcode',not_found=None)
        if c is None or isinstance(c,(list,str)):miss.add(x);continue
        iso.setdefault(int(c),cc.convert(int(c),src='GWcode',to='ISO2'));q.append(nm(int(c)))
    return ', '.join(q[:-1])+' e '+q[-1] if len(q)>1 else q[0] if q else s
V=[]
for y in range(1946,2026):
    if y<1989:V.append(dict(y=y,d=M[y],g=sorted(set(G[y]))))
    else:
        Z=BD[BD.year==y].copy();Z.loc[(Z.location=='Israel')&Z.side_b.str.contains('Hamas|Fatah|PIJ',na=False),'location']='Gaza';q=Z.groupby('location').deaths_best.sum().sort_values(ascending=False)[:3];V.append(dict(y=y,d=int(pv.loc[y,'state-based']),c=int(pv.loc[y,'one-sided']),t=[[loc(a),int(b)] for a,b in q.items()]))
o1=RG[RG.violence_type=='one-sided'].copy()
print('totale',sum(v['d'] for v in V),sum(v['d'] for v in V if v['y']<1989),'civili',sum(v.get('c',0) for v in V));print([ (v['y'],v.get('t') or v.get('g')) for v in V][::6]);print(miss)
# regimi
R=pd.read_csv(D+'reg.csv');R=R[R.v2x_regime.notna()];R.COWcode=R.COWcode.replace({255:260,679:678,345:340});d=a=0
for r in R.itertuples():
    y=int(r.year)
    if 1946<=y<=2025 and r.COWcode==r.COWcode and any(s<=y<=(2025 if e>=last else e) for s,e in st.get(int(r.COWcode),[])):
        if r.v2x_regime>=2:d+=1
        else:a+=1
print('anni-Paese',d,a,d/(d+a))
json.dump(dict(V=V,P=PA,R=[d,a]),open('src/dati.json','w'),ensure_ascii=False,separators=(',',':'))
