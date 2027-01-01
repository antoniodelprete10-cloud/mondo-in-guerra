import json,math,geonamescache
from shapely.geometry import shape,box,Point,mapping
from shapely.ops import unary_union as U
T='/tmp/geo26/';V=json.load(open('viste.json'))
NE={}
for f in json.load(open('/home/claude/geo/ne_10m_admin_0_countries.json'))['features']:
    p=f['properties'];NE[p['ADM0_A3']]=shape(f['geometry']).buffer(0)
ds=lambda d:shape(json.load(open(T+f'ds_{d}.json'))['features'][0]['geometry']).buffer(0)
A,B=ds('20260101'),ds('20261231')
# la Crimea torna nel contorno ucraino riconosciuto
cr=NE['RUS'].intersection(box(32.2,44.2,36.66,46.25));cr=U([g for g in getattr(cr,'geoms',[cr]) if g.centroid.x<36.6 and not(g.centroid.x>36.55)])
NE['UKR']=NE['UKR'].union(cr).buffer(.012).buffer(-.012);NE['RUS']=NE['RUS'].difference(cr.buffer(.012))
def enc(g,tol,nd):
    g=g.simplify(tol) if tol else g;o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.is_empty:continue
        for r in [p.exterior,*p.interiors]:
            c=[(round(x,nd),round(y,nd)) for x,y in r.coords];k=10**nd;q=[];lx=ly=0
            for x,y in c:
                X,Y=round(x*k),round(y*k)
                if q and X==lx and Y==ly:continue
                q+=[X-lx,Y-ly];lx,ly=X,Y
            if len(q)>6:o.append(q)
    return [nd,o]
def adm(c,l):return {x['properties']['shapeName']+('' if i<0 else ''):shape(x['geometry']).buffer(0) for i,x in enumerate(json.load(open(T+f'{c}-ADM{l}.json'))['features'])}
def feats(c,l):return [(x['properties']['shapeName'],shape(x['geometry']).buffer(0)) for x in json.load(open(T+f'{c}-ADM{l}.json'))['features']]
def area(g):
    import shapely,numpy as np
    return shapely.transform(g,lambda q:np.column_stack((6371*math.radians(1)*q[:,0],6371*np.sin(np.radians(q[:,1]))))).area
O={}
def add(k,**z):O.setdefault(k,{}).setdefault('L',{}).update(z)
ua=NE['UKR'];oc=B.union(cr).intersection(ua.buffer(.02));oc0=A.union(cr).intersection(ua.buffer(.02))
g_ru,g_ua=B.difference(A),A.difference(B)
add('ua',occ=enc(oc,0,3),occ0=enc(oc0,0,3),piu=enc(g_ru,0,3),meno=enc(g_ua,0,3))
def enl(g,tol,nd):
    import shapely.ops as so
    g=so.linemerge(g) if g.geom_type=='MultiLineString' else g;g=g.simplify(tol);k=10**nd;o=[]
    for l in getattr(g,'geoms',[g]):
        if l.geom_type!='LineString' or l.length<.02:continue
        q=[];a=b=0
        for x,y in l.coords:
            X,Y=round(x*k),round(y*k);q+=[X-a,Y-b];a,b=X,Y
        o.append(q)
    return [nd,o]
fr=lambda o,c,d:o.boundary.intersection(c.buffer(-d))
add('ua',fr=enl(fr(oc,ua.buffer(.01).buffer(-.01),.035),0,3),fr0=enl(fr(oc0,ua,.035),0,3))
STAT={'ua':[round(area(oc)),round(area(oc)/603628*100,1),round(area(g_ru)),round(area(g_ua))]}
# SUDAN, elaborazione Radar per distretto: motivi e fonti in sudan_fonti.py
from sudan_fonti import S
S={k:'|'.join(n for v in q for n in v[0].split('|')) for k,q in S.items()}
F=feats('SDN',2);names={n for n,_ in F};W={}
for k,v in S.items():
    for n in v.split('|'):
        assert n in names,n;W[n]=k
gr={}
for n,g in F:gr.setdefault(W.get(n,'saf'),[]).append(g.buffer(.004))
print('SDN',{k:len(v) for k,v in gr.items()},sum(map(len,gr.values())))
tot=sum(area(g) for _,g in F)
STAT['sd']={k:round(sum(area(g) for n,g in F if W.get(n,'saf')==k)/tot*100) for k in gr}
add('sd',**{k:enc(U(v),.004,3) for k,v in gr.items()})
add('sd',fr=enl(fr(U(gr['rsf']).buffer(.01).buffer(-.01),NE['SDN'],.06),.004,3))
# YEMEN per distretti
Y=feats('YEM',2);G1=feats('YEM',1);print([n for n,_ in G1])
def gov(g):
    c=g.representative_point()
    return max(G1,key=lambda q:q[1].intersection(g).area)[0]
yg=[(n,gov(g),g) for n,g in Y]
json.dump(sorted([b,a] for a,b,_ in yg),open('/tmp/geo26/yem.txt','w'),ensure_ascii=False)
O['_y']=None;del O['_y']
globals().update(yg=yg)
hg={"'Amran Governorate","Al Mahwit Governorate","Dhamar Governorate","Ibb Governorate","Raymah Governorate","Sanʿaʾ","Sanʿaʾ Governorate","Al Hudaydah Governorate","Al Bayda' Governorate","Hajjah Governorate","Sa'dah Governorate"}
GG=lambda g:g.replace('‘',"'")
hd={("Ta'izz Governorate",n) for n in "Al Makha|Dhubab|Mawza'|Al Wazi'yah|Maqbanah|Shar'ab Ar Rawnah|Shar'ab As Salam|At Ta'iziyah|Mawiyah|Dimnat Khadir|Hayfan|As Silw|Ash Shamayatayn".split('|')}|{("Ma'rib Governorate",n) for n in "Sirwah|Harib Al Qaramish|Bidbadah|Majzar|Jabal Murad|Al Jubah|Mahliyah|Rahabah|Al Abdiyah|Madghal Al Jid'an".split('|')}|{("Al Jawf Governorate",n) for n in "Al Ghayl|Al Khalaq|Al Maslub|Al Mutun|Az Zahir|Al Humaydat|Al Matammah|Kharab Al Marashi|Barat Al Anan|Rajuzah".split('|')}|{("Ad Dali' Governorate",n) for n in "Damt|Juban".split('|')}
cd={("Ta'izz Governorate",n) for n in "Salah|Sabir Al Mawadim|Mashr'ah Wa Hadnan|Al Misrakh|Jabal Habashi|Al Ma'afer|Al Mawasit|Sami'|Al Qahirah|Al Mudhaffar".split('|')}|{("Lahij Governorate",n) for n in "Al Maqatirah|Tur Al Bahah|Al Madaribah Wa Al Aarah|Al Qubaytah".split('|')}|{("Ma'rib Governorate","Raghwan"),("Al Jawf Governorate","Al Hazm"),("Al Jawf Governorate","Khab wa Ash Sha'f"),("Ad Dali' Governorate","Qa'tabah"),("Hajjah Governorate","Harad"),("Hajjah Governorate","Hayran")}
gd={("Hajjah Governorate","Midi")}
al={(GG(g),n) for n,g,_ in yg};assert not (hd|cd|gd)-al,(hd|cd|gd)-al
y={'h':[],'c':[],'g':[]}
for n,g,s in yg:
    k=(GG(g),n);y['g' if k in gd else 'c' if k in cd else 'h' if k in hd or GG(g) in hg else 'g'].append(s.buffer(.004))
add('ye',h=enc(U(y['h']),.006,3),c=enc(U(y['c']),.006,3),g=enc(U(y['g']),.006,3))
add('ye',fr=enl(fr(U(y['h']).buffer(.02).buffer(-.02),NE['YEM'],.06),.005,3))
print('YE',{k:len(v) for k,v in y.items()})
M=feats('MMR',3)
mm=dict(aa="Ponnagyun|Kyauktaw|Mrauk-U|Minbya|Pauktaw|Myebon|Rathedaung|Buthidaung|Maungdaw|Ramree|Thandwe|Gwa|Toungup|Ann|Paletwa",tn="Namhkan|Manton|Namtu|Namhsan",mn="Kutkai|Laukkaing|Konkyan",al="Matupi|Mansi")
nm=[n for n,_ in M]
for k,v in mm.items():
    v=v.split('|');assert all(nm.count(x)==1 for x in v),[x for x in v if nm.count(x)!=1]
    add('mm',**{k:enc(U([g.buffer(.004) for n,g in M if n in v]),.006,3)})
SY=feats('SYR',2);add('sy',dr=enc(U([g.buffer(.003) for n,g in SY if n in('As-Sweida','Salkhad','Shahba')]),.003,3))
# Libano: fascia dal confine con Israele, larghezza scelta per dare l'area pubblicata (circa 600 kmq)
LB=U([g.buffer(.0005) for _,g in feats('LBN',2)]).buffer(-.0005);IS=NE['ISR']
import shapely,numpy as np
pj=lambda g,i=1:shapely.transform(g,lambda q:np.column_stack((q[:,0]*(111.32*math.cos(math.radians(33.2)))**i,q[:,1]*110.95**i)))
lk=pj(LB);conf=lk.boundary.intersection(pj(IS).buffer(2)).intersection(pj(box(35.0,33.0,35.64,33.29)));best=None
for d in np.arange(3,14,.1):
    z=lk.intersection(conf.buffer(d))
    if z.area>=605:best=d;break
print('LB fascia km',best,z.area);zl=pj(z,-1);add('lb',occ=enc(zl,.001,4));NE['LBN']=LB
P=dict(feats('PSE',2));GZ=['North Gaza','Gaza','Deir Al Balah','Khan Yunis','Rafah'];NE['GAZ']=U([P[n].buffer(.0003) for n in GZ]).buffer(-.0003)
add('gaza',gov=enc(U([P[n].boundary.buffer(.0001) for n in GZ]),0,4))
NE['PSX']=NE['PSX'].difference(box(34,31,34.6,31.65)).union(NE['GAZ']) if 'PSX' in NE else NE['GAZ']
def reg(k,c,l,**g):
    Fz=feats(c,l)
    for key,v in g.items():
        v=v.split('|');assert all(x in [n for n,_ in Fz] for x in v),(k,v)
        yield key,[q.buffer(.004) for n,q in Fz if n in v]
ZO={}
for k,c,l,g in [('so','SOM',1,dict(roc='Middle Juba',zon='Lower Shebelle|Lower Juba|Middle Shebelle|Hiiraan|Bay|Bakool|Gedo',isi='Bari')),('ng','NGA',1,dict(je='Borno',ba='Zamfara|Katsina|Sokoto',te='Plateau')),('pk','PAK',1,dict(tt='Khyber Pakhtunkhwa',bl='Balochistan')),('co','COL',1,dict(at='Antioquia|Norte de Santander|Tolima|Cauca')),('ht','HTI',1,dict(at="Département de l'Ouest|Artibonite Department|Département du Sud-Est")),('et','ETH',1,dict(tig='Tigray',amh='Amhara')),('cd','COD',2,dict(com='Masisi|Rutshuru|Walikale|Fizi|Uvira|Mwenga|Walungu')),
 ('sahel','MLI',1,dict(jn='Mopti|Segou|Tombouctou')),('sahel','BFA',1,dict(jn='Boucle du Mouhoun|Nord|Sahel|Centre-Nord|Est')),('sahel','NER',1,dict(isi='Tillaberi')),('sahel','MLI',2,dict(isi='Menaka'))]:
    for key,q in reg(k,c,l,**g):ZO.setdefault((k,key),[]).extend(q)
for (k,key),q in ZO.items():add(k,**{key:enc(U(q),.008,3)})
FOC=dict(ua=['UKR'],ye=['YEM'],pk=['PAK','AFG'],lb=['LBN'],ng=['NGA'],sd=['SDN'],ir=['IRN'],sahel=['MLI','BFA','NER'],et=['ETH'],so=['SOM','SOL'],mm=['MMR'],gaza=['GAZ'],cd=['COD'],sy=['SYR'],co=['COL'],ht=['HTI'],ve=['VEN'],cu=['CUB'])
CC={'ua':'UA RU MD RO BY','ye':'YE SA OM ER DJ','pk':'PK AF IR IN','lb':'LB IL SY','ng':'NG NE CM TD BJ','sd':'SD SS TD ET EG ER','ir':'IR IQ KW SA QA AE OM BH AF TM AZ','sahel':'ML BF NE DZ CI NG GH SN MR','et':'ET ER SD DJ','so':'SO ET KE DJ YE','mm':'MM BD TH CN IN LA','gaza':'PS IL EG','cd':'CD RW UG BI','sy':'SY LB IL IQ JO TR','co':'CO VE EC PE BR PA','ht':'HT DO','ve':'VE CO GY BR TT','cu':'CU BS JM US HT'}
IT={'Kyiv':'Kiev','Sanaa':"Sana'a",'Mukalla':'Mukalla','Khartoum':'Khartum','Mogadishu':'Mogadiscio','Port-au-Prince':'Port-au-Prince','Havana':"L'Avana",'Damascus':'Damasco','Beirut':'Beirut','Tehran':'Teheran','Baghdad':'Baghdad','Kuwait City':'Kuwait','Dubai':'Dubai','Riyadh':'Riad','Jeddah':'Gedda','Dushanbe':'Dushanbe','Jerusalem':'Gerusalemme','Rostov-na-Donu':'Rostov','Sevastopol':'Sebastopoli','Simferopol':'Simferopoli','Addis Ababa':'Addis Abeba',"Mek'ele":'Macallè','Aksum':'Axum','Asmara':'Asmara','Djibouti':'Gibuti','Medellín':'Medellín','Port Sudan':'Port Sudan','Bogotá':'Bogotá','Cap-Haïtien':'Cap-Haïtien','Latakia':'Latakia','Chișinău':'Chisinau','Isfahan':'Isfahan','Shiraz':'Shiraz','Gaza':'Gaza','Nay Pyi Taw':'Naypyidaw','Yangon':'Yangon','Hodeidah':'Hodeida',"Al Ḩudaydah":'Hodeida','Ta`izz':'Taiz',"Ta'izz":'Taiz','Sanaá':"Sana'a",'Al Mukallā':'Mukalla','Santiago de Cuba':'Santiago','Nyala':'Nyala','Omdurman':'Omdurman','Al Fāshir':'El Fasher','Port Said':'Porto Said','Aleppo':'Aleppo','Deir ez-Zor':'Deir ez-Zor','Homs':'Homs','Haifa':'Haifa','Tyre':'Tiro','Sidon':'Sidone','Acre':'Acri','Zaporizhzhya':'Zaporizhzhia','Kryvyy Rih':'Kryvyi Rih','Kharkiv':'Kharkiv','Dnipro':'Dnipro','Bahmut':'Bakhmut','Antakya':'Antiochia','Kisangani':'Kisangani'}
import re,unicodedata
def pul(s):
    if s in IT:return IT[s]
    t=''.join(c for c in unicodedata.normalize('NFD',s) if c not in '\u0304\u0331\u0323\u0325\u0324\u0327\u0307\u0306\u02bb\u02bc' or False);t=unicodedata.normalize('NFC',t).replace('‘',"'").replace('’',"'").replace('`',"'");return IT.get(t,t)
PR={'ua':[('Kiev',50.45,30.52),('Kharkiv',49.99,36.23),('Dnipro',48.46,35.04),('Odessa',46.48,30.73),('Zaporizhzhia',47.84,35.14),('Donetsk',48.0,37.8),('Luhansk',48.57,39.33),('Mariupol',47.1,37.55),('Kherson',46.64,32.61),('Sebastopoli',44.6,33.53),('Simferopoli',44.95,34.1),('Melitopol',46.85,35.37),('Sumy',50.91,34.8),('Kramatorsk',48.74,37.58),('Pokrovsk',48.28,37.18),('Kupiansk',49.71,37.61),('Huliaipole',47.66,36.26),('Kostiantynivka',48.53,37.71),('Lyman',48.99,37.8),('Vovchansk',50.29,36.94),('Sloviansk',48.85,37.6),('Siversk',48.87,38.1),('Bakhmut',48.59,38.0),('Orikhiv',47.57,35.79),('Izium',49.21,37.25),('Chasiv Yar',48.59,37.84),('Dobropillia',48.47,37.08),('Toretsk',48.4,37.85),('Velyka Novosilka',47.84,36.84),('Tokmak',47.25,35.71),('Berdiansk',46.76,36.8),('Enerhodar',47.5,34.66),('Kryvyi Rih',47.91,33.39),('Mykolaiv',46.97,32.0),('Poltava',49.59,34.55),('Severodonetsk',48.95,38.49),('Kerch',45.36,36.47),('Belgorod',50.6,36.59),('Kursk',51.73,36.19),('Rostov',47.24,39.71),('Voronezh',51.67,39.18),('Cernihiv',51.5,31.29)],
'sd':[('Khartum',15.55,32.53),('El Fasher',13.63,25.35),('Nyala',12.05,24.88),('El Obeid',13.18,30.22),('Port Sudan',19.62,37.22),('El Geneina',13.45,22.45),('Babanusa',11.33,27.8),('Kadugli',11.01,29.72),('En Nahud',12.7,28.43),('Ed Damazin',11.79,34.36),('Kurmuk',10.55,34.28),('Gallabat',12.97,36.15),('Gedaref',14.03,35.38),('Kassala',15.45,36.4),('Heglig',10.0,29.4),('Ed Daein',11.46,26.13),('Zalingei',12.91,23.47),('Tawila',13.5,24.87),('Dongola',19.18,30.48),('Atbara',17.7,33.99),('Wad Medani',14.4,33.52),('Kosti',13.16,32.66),('Dilling',12.05,29.65)],
'ye':[("Sana'a",15.35,44.2),('Aden',12.79,45.03),('Taiz',13.58,44.02),('Mokha',13.32,43.25),('Hodeida',14.8,42.95),('Marib',15.46,45.33),("Sa'da",16.94,43.76),('Bab el-Mandeb',12.6,43.35),('Al Hazm',16.16,44.78),('At Turbah',13.21,44.12),('Ibb',13.97,44.17),('Ataq',14.54,46.83),('Najran',17.49,44.13),('Gizan',16.89,42.55),('Mukalla',14.54,49.12),('Al Bayda',13.98,45.57),("Ad Dali'",13.7,44.73)],
'et':[('Gonder',12.6,37.47),('Bahir Dar',11.59,37.39),('Dessie',11.13,39.63),('Lalibela',12.03,39.04),('Weldiya',11.83,39.6),('Humera',14.28,36.62),('Semera',11.79,41.0),('Asmara',15.33,38.93),('Debre Tabor',11.85,38.01)],
'cd':[('Kisangani',.52,25.2),('Kigali',-1.95,30.06),('Bujumbura',-3.38,29.36),('Kindu',-2.94,25.92)],
'lb':[('Beirut',33.89,35.5),('Tiro',33.27,35.2),('Sidone',33.56,35.37),('Nabatieh',33.38,35.48),('Khiam',33.33,35.61),('Bint Jbeil',33.12,35.43),('Naqoura',33.12,35.14),('Marjayoun',33.36,35.59),('Aita al Shaab',33.1,35.33),('Kiryat Shmona',33.21,35.57),('Nahariya',33.0,35.1),('Zahle',33.85,35.9),('Haddatha',33.17,35.39),('Majdal Zoun',33.16,35.23)],
'gaza':[('Gaza',31.51,34.46),('Khan Yunis',31.35,34.3),('Rafah',31.28,34.25),('Jabalia',31.53,34.48),('Deir al Balah',31.42,34.35),('Beit Lahia',31.55,34.5),('Beit Hanun',31.54,34.54),('Nuseirat',31.45,34.39),('Sderot',31.52,34.6)],
'mm':[('Yangon',16.84,96.17),('Mandalay',21.97,96.08),('Naypyidaw',19.75,96.1),('Sittwe',20.15,92.9),('Kyaukphyu',19.43,93.55),('Lashio',22.93,97.75),('Myitkyina',25.38,97.4),('Bhamo',24.25,97.23),('Mindat',21.37,93.97),('Myawaddy',16.69,98.51),('Falam',22.91,93.68),('Kutkai',23.45,97.94),('Mogok',22.92,96.5),('Loikaw',19.67,97.21)],
'sy':[('Damasco',33.51,36.29),('Aleppo',36.2,37.16),('Homs',34.73,36.72),('Sweida',32.71,36.57),('Quneitra',33.12,35.82),('Raqqa',35.95,39.01),('Deir ez-Zor',35.34,40.14),('Hasakah',36.5,40.75),('Latakia',35.52,35.79)],
'pk':[('Islamabad',33.69,73.05),('Kabul',34.53,69.17),('Kandahar',31.61,65.71),('Quetta',30.19,67.0),('Peshawar',34.01,71.58),('Karachi',24.87,67.0),('Lahore',31.55,74.34),('Gwadar',25.12,62.32)],
'so':[('Mogadiscio',2.04,45.34),('Baidoa',3.11,43.65),('Chisimaio',-.36,42.55),('Bosaso',11.28,49.18),('Hargeisa',9.56,44.06),('Beledweyne',4.74,45.2),('Merca',1.72,44.77)],
'ng':[('Abuja',9.06,7.49),('Lagos',6.45,3.39),('Maiduguri',11.85,13.16),('Kano',12.0,8.52),('Sokoto',13.06,5.24),('Gusau',12.17,6.66),('Jos',9.92,8.89),('Katsina',12.99,7.6),('Kaduna',10.52,7.44)],
'sahel':[('Bamako',12.64,-8.0),('Gao',16.27,-.04),('Timbuctù',16.77,-3.0),('Kidal',18.44,1.41),('Ouagadougou',12.37,-1.53),('Djibo',14.1,-1.63),('Niamey',13.51,2.11),('Tillabéri',14.21,1.45),('Mopti',14.48,-4.18),('Kayes',14.45,-11.44),('Agadez',16.97,7.99)],
'ir':[('Teheran',35.69,51.42),('Isfahan',32.65,51.67),('Bandar Abbas',27.19,56.28),('Natanz',33.51,51.92),('Bushehr',28.97,50.84),('Dubai',25.2,55.27),('Doha',25.29,51.53),('Kuwait',29.37,47.98),('Manama',26.22,50.58),('Baghdad',33.31,44.37)],
'co':[('Bogotá',4.71,-74.07),('Medellín',6.24,-75.57),('Cali',3.45,-76.53),('Cúcuta',7.89,-72.5),('Ocaña',8.24,-73.36),('Segovia',7.08,-74.7),('Popayán',2.44,-76.61)],
'ht':[('Port-au-Prince',18.54,-72.34),('Carrefour',18.53,-72.41),('Cap-Haïtien',19.76,-72.2),('Gonaïves',19.45,-72.69),('Les Cayes',18.19,-73.75),('Jacmel',18.23,-72.53)],
've':[('Caracas',10.49,-66.88),('Maracaibo',10.64,-71.61),('Valencia',10.16,-68.0),('Maracay',10.25,-67.6)],
'cu':[("L'Avana",23.13,-82.38),('Santiago',20.02,-75.82),('Camagüey',21.38,-77.92),('Holguín',20.89,-76.26),('Guantánamo',20.14,-75.21),('Miami',25.77,-80.19)]}
gc=geonamescache.GeonamesCache(min_city_population=5000).get_cities().values()
for k,(w,n,e,s) in V.items():
    bx=box(w-.3,s-.3,e+.3,n+.3);foc=U([NE[c] for c in FOC[k] if c in NE]).intersection(bx);sz=max(e-w,n-s);tol=sz/3500;nd=3 if sz>2 else 4
    conf=[]
    for c,g in NE.items():
        if c in FOC[k] or c=='GAZ':continue
        if g.intersects(bx):conf.append(g.intersection(bx))
    O.setdefault(k,{'L':{}});O[k]['foc']=enc(foc,tol,nd);O[k]['alt']=enc(U([g.simplify(tol) for g in conf]) if 0 else shapely.MultiPolygon([p for g in conf for p in getattr(g.simplify(tol),'geoms',[g.simplify(tol)]) if p.geom_type=='Polygon' and not p.is_empty]),0,nd)
    L=[c for c in gc if c['countrycode'] in CC[k].split() and w<c['longitude']<e and s<c['latitude']<n]
    fc=set(CC[k].split()[:3 if k in('sahel',) else 2 if k=='pk' else 1]);L.sort(key=lambda c:-c['population']*(4 if c['countrycode'] in fc else 1))
    seen=[(a,b) for _,a,b in PR.get(k,[])];out=[[q,a,b,1] for q,a,b in PR.get(k,[]) if s<a<n and w<b<e];n0=len(out)
    for c in L:
        if pul(c['name']) in [o[0] for o in out] or (k=='gaza' and c['countrycode']=='PS' and c['name'].startswith('Bayt')):continue
        if any(abs(c['latitude']-a)<max(sz/170,.1 if k=='ua' else .018 if sz<2 else 0) and abs(c['longitude']-b)<max(sz/170,.14 if k=='ua' else .018 if sz<2 else 0) for a,b in seen):continue
        if re.search('Voznesen|Shakhtarske|Refugee|Camp$|Cemetery|CPF|Gorod|Rayon|Raion|district|kvartal|Cité',c['name']):continue
        seen.append((c['latitude'],c['longitude']));out.append([pul(c['name']),round(c['latitude'],3),round(c['longitude'],3),1 if c['countrycode'] in fc else 0])
        if len(out)>=(190 if k=='ua' else 130):break
    O[k]['cit']=out;O[k]['box']=[w,n,e,s];O[k]['casa']=json.load(open('case.json'))[k]
json.dump(O,open('src/geo.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(STAT,open('src/stat.json','w'));print(STAT,{k:len(json.dumps(v))//1000 for k,v in O.items()})
for k in('ua','ye','sd','cd','et','lb','mm','gaza'):print(k,[c[0] for c in O[k]['cit'][:45]])
