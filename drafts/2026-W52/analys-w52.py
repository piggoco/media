import statistics as st, datetime as dt
from zoneinfo import ZoneInfo
from collections import Counter
UTC=ZoneInfo('UTC'); SE=ZoneInfo('Europe/Stockholm')
t=lambda s: dt.datetime.strptime(s,'%Y%m%d%H%M%S').replace(tzinfo=UTC).astimezone(SE)
run=dt.datetime(2026,12,19,9,0,tzinfo=SE); w8=run-dt.timedelta(weeks=8)
# Metricool TikTok-inlägg hämtat 19/12 (tid UTC, id, visningar, gilla, komm, delningar, räckvidd; förra veckans visningar)
tk=[("20261129170952","W48-04",668,5,0,0,563,638),("20261129090315","W48-03",650,19,0,1,584,616),("20261127171210","W48-01",1830,15,0,0,1541,1807),
("20261117170713","W46-02",638,9,0,2,572,624),("20261116171118","W46-01",2106,14,1,1,1899,2006),("20261115170753","W46-03",521,7,0,0,426,515),
("20261114170753","W46-04",660,4,0,0,568,639),("20261108170335","W45-03",306,1,0,0,285,300),("20261105110322","W45-04",1403,36,0,3,1187,1385),
("20261103171136","W45-01",11269,112,4,10,9845,11082)]
assert all(t(r[0])>=w8 for r in tk)
base=st.median(r[2] for r in tk); print('8v från',w8.date(),'n',len(tk),'median',base)
for r in sorted(tk,key=lambda r:-r[2]): print(r[1],r[2],f"idx {r[2]/base:.2f}",f"(+{r[2]-r[7]})")
print('dagar sedan senaste TikTok',(run.date()-t(tk[0][0]).date()).days,'senaste inlägg alla (LI 30/11)',(run.date()-dt.date(2026,11,30)).days)
tv={'1128':1995,'1129':1638,'1130':1225,'1201':682,'1202':507,'1203':414,'1204':497,'1205':537,'1206':514,'1207':378,'1208':358,'1209':356,'1210':243,'1211':360,'1212':329,'1213':330,'1214':357,'1215':450,'1216':358,'1217':347,'1218':None}
pv={'1205':9,'1206':8,'1207':2,'1208':5,'1209':4,'1210':4,'1211':9,'1212':3,'1213':8,'1214':7,'1215':6,'1216':4,'1217':5,'1218':None}
cur=[f'12{d}' for d in range(12,19)]; prev=[f'12{d:02d}' for d in range(5,12)]
S=lambda m,ks: sum(m.get(k) or 0 for k in ks)
a,b=S(tv,cur),S(tv,prev); print('TT visningar 12–18/12 (18/12 saknas)',a,'5–11/12',b,f'{(a/b-1)*100:.1f}%')
a6=a/6; b7=b/7; print('snitt/dag',round(a6),round(b7),f'{(a6/b7-1)*100:.1f}%'); print('profil',S(pv,cur),S(pv,prev))
print('28/11 -> 17/12',f"{(tv['1217']/tv['1128']-1)*100:.0f}%")
igr={'1205':7,'1206':3,'1207':3,'1208':3,'1209':0,'1210':1,'1211':1,'1212':2}
igv={'1205':14,'1206':10,'1207':4,'1208':6,'1210':3,'1211':1,'1212':7,'1216':1}
print('IG räckvidd',S(igr,cur),S(igr,prev),'visn',S(igv,cur),S(igv,prev)); fb={'1206':9,'1215':2}; print('FB',S(fb,cur),S(fb,prev)); li={'1205':2,'1206':1,'1208':3,'1213':1}; print('LI',S(li,cur),S(li,prev))
print('IG studietips',st.mean([173,130,135]),'idx vs 83',round(st.mean([173,130,135])/83,2)); print('IG reels övriga',st.mean([45,32,69]))
print(f'LI klick/visn PDF {(49+4)/(86+58)*100:.1f}% bild {(2+6)/(46+109)*100:.1f}%')
pl={'W47':12,'W48':10,'W49':10,'W50':10,'W51':10}; print('planerat W47–W51',sum(pl.values()),'publicerat 9',f'{9/sum(pl.values())*100:.0f}%')
posts=[('01','TT','R','Skolliv'),('02','TT','R','Skolliv'),('02','IG','R','Skolliv'),('03','TT','R','Skolliv'),('04','TT','E','Säljtips'),('04','IG','E','Säljtips'),('05','IG','K','Förtjänsten'),('06','LI','F','Grupperna'),('07','FB','K','Så funkar det'),('08','FB','E','Säljtips')]
n=len(posts); print(n,{k:v/n for k,v in Counter(p[2] for p in posts).items()},Counter(p[3] for p in posts),Counter(p[1] for p in posts)); print('25*8',25*8, 'dagar sedan prislistan', (run.date()-dt.date(2026,11,2)).days)
print([ (d, (dt.date(2026,12,d)).strftime('%a')) for d in range(21,28)])
