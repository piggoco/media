import statistics as st, datetime as dt
from zoneinfo import ZoneInfo
UTC=ZoneInfo('UTC'); SE=ZoneInfo('Europe/Stockholm')
t=lambda s: dt.datetime.strptime(s,'%Y%m%d%H%M%S').replace(tzinfo=UTC).astimezone(SE)
run=dt.datetime(2026,12,26,9,0,tzinfo=SE); w8=run-dt.timedelta(weeks=8)
# Metricool TikTok-inlägg hämtat 26/12 (TKPO02, id, visningar 26/12, visningar 19/12)
tk=[("20261129170952","W48-04",678,668),("20261129090315","W48-03",667,650),("20261127171210","W48-01",1845,1830),
("20261117170713","W46-02",645,638),("20261116171118","W46-01",2183,2106),("20261115170753","W46-03",521,521),
("20261114170753","W46-04",667,660),("20261108170335","W45-03",307,306),("20261105110322","W45-04",1411,1403),("20261103171136","W45-01",11348,11269)]
inw=[r for r in tk if t(r[0])>=w8]
base=st.median(r[2] for r in inw); print('8v från',w8.date(),'n',len(inw),'median',base)
for r in sorted(inw,key=lambda r:-r[2]): print(r[1],r[2],f"idx {r[2]/base:.2f}",f"(+{r[2]-r[3]})")
print('utanför fönstret:',[r[1] for r in tk if t(r[0])<w8])
print('dagar sedan senaste TikTok',(run.date()-t(tk[0][0]).date()).days,'senaste inlägg alla (LI 30/11)',(run.date()-dt.date(2026,11,30)).days)
tv={'1212':329,'1213':330,'1214':357,'1215':450,'1216':358,'1217':347,'1218':163,'1219':144,'1220':129,'1221':117,'1222':115,'1223':161,'1224':107,'1225':None}
pv={'1212':3,'1213':8,'1214':7,'1215':6,'1216':4,'1217':5,'1218':3,'1219':1,'1220':3,'1221':2,'1222':1,'1223':3,'1224':3,'1225':None}
cur=[f'12{d}' for d in range(19,26)]; prev=[f'12{d}' for d in range(12,19)]
S=lambda m,ks: sum(m.get(k) or 0 for k in ks); n=lambda m,ks: sum(1 for k in ks if m.get(k) is not None)
a,b=S(tv,cur),S(tv,prev); print('TT visningar 19–25/12',a,f'({n(tv,cur)} dagar)','12–18/12',b,f'({n(tv,prev)} dagar)')
a6=a/n(tv,cur); b7=b/n(tv,prev); print('snitt/dag',round(a6),round(b7),f'{(a6/b7-1)*100:.1f}%'); print('profilvisningar',S(pv,cur),S(pv,prev))
print('TT följare 19/12 667 -> 25/12 664:',664-667)
print('IG räckvidd 19–25/12 0, 12–18/12', 2, '| FB mediavisningar 0 vs', 2, '| LI visningar', 1, 'vs', 1, '(LI 13/12 och 22/12)')
pl={'W47':12,'W48':10,'W49':10,'W50':10,'W51':10,'W52':10}; print('planerat W47–W52',sum(pl.values()),'publicerat 9',f'{9/sum(pl.values())*100:.0f}%')
from collections import Counter
posts=[('01','TT','R','Skolliv'),('02','TT','R','Skolliv'),('02','IG','R','Skolliv'),('03','TT','R','Skolliv'),('04','TT','E','Säljtips'),('04','IG','E','Säljtips'),('05','IG','K','Förtjänsten'),('06','LI','F','Grupperna'),('07','FB','K','Så funkar det'),('08','FB','E','Säljtips')]
ideas={'01':'R','02':'R','03':'R','04':'E','05':'K','06':'F','07':'K','08':'E'}
c=Counter(ideas.values()); print('mix idéer',{k:f'{v/8*100:.1f}%' for k,v in c.items()}); print('per plattform',Counter(p[1] for p in posts))
pil={'01':'Skolliv','02':'Skolliv','03':'Skolliv','04':'Säljtips','05':'Förtjänsten','06':'Grupperna','07':'Så funkar det','08':'Säljtips'}; print('pelare',{k:f'{v/8*100:.1f}%' for k,v in Counter(pil.values()).items()})
print('25*8 =',25*8,'| prislistan är',(run.date()-dt.date(2026,11,2)).days,'dagar gammal')
print([(d,dt.date(2026,12,d).strftime('%a')) for d in range(28,32)],dt.date(2027,1,3).strftime('%a'), 'ISO', dt.date(2026,12,28).isocalendar())
