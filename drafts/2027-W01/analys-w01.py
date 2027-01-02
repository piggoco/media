import statistics as st, datetime as dt, json, sys
from zoneinfo import ZoneInfo
UTC=ZoneInfo('UTC'); SE=ZoneInfo('Europe/Stockholm')
t=lambda s: dt.datetime.strptime(s,'%Y%m%d%H%M%S').replace(tzinfo=UTC).astimezone(SE)
run=dt.datetime(2027,1,2,9,0,tzinfo=SE); w8=run-dt.timedelta(weeks=8)
# TikTok-inlägg (TKPO02, id, visningar 2/1, visningar 26/12 från analys-w53)
tk=[("20261129170952","W48-04",683,678),("20261129090315","W48-03",678,667),("20261127171210","W48-01",1857,1845),
("20261117170713","W46-02",650,645),("20261116171118","W46-01",2256,2183),("20261115170753","W46-03",523,521),
("20261114170753","W46-04",672,667),("20261108170335","W45-03",307,307),("20261105110322","W45-04",1418,1411),("20261103171136","W45-01",11380,11348)]
inw=[r for r in tk if t(r[0])>=w8]; base=st.median(r[2] for r in inw)
print('8v från',w8.date(),'n',len(inw),'median',base)
for r in sorted(inw,key=lambda r:-r[2]): print(' ',r[1],r[2],f"idx {r[2]/base:.2f}",f"(+{r[2]-r[3]} sedan 26/12)")
print('utanför fönstret:',[r[1] for r in tk if t(r[0])<w8])
print('dagar sedan senaste TikTok',(run.date()-t(tk[0][0]).date()).days,'| senaste inlägg alla (LI 30/11)',(run.date()-dt.date(2026,11,30)).days)
tv={'1219':144,'1220':129,'1221':117,'1222':115,'1223':161,'1224':107,'1225':121,'1226':92,'1227':111,'1228':96,'1229':88,'1230':78,'1231':0,'0101':None}
pv={'1219':1,'1220':3,'1221':2,'1222':1,'1223':3,'1224':3,'1225':1,'1226':0,'1227':1,'1228':0,'1229':1,'1230':1,'1231':0,'0101':None}
cur=['1226','1227','1228','1229','1230','1231','0101']; prev=['1219','1220','1221','1222','1223','1224','1225']
S=lambda m,ks: sum(m.get(k) or 0 for k in ks); n=lambda m,ks: sum(1 for k in ks if m.get(k) is not None)
cur_ok=['1226','1227','1228','1229','1230']  # 31/12 = 0 ser ut som saknat dagsvärde, 1/1 saknas
a=S(tv,cur_ok); b=S(tv,prev)
print('TT visningar 26–30/12',a,'(5 dagar med data) snitt',round(a/5,1),'| 19–25/12',b,'snitt',round(b/7,1),f'{((a/5)/(b/7)-1)*100:.1f}%')
print('profilvisningar 26–30/12',S(pv,cur_ok),'| 19–25/12',S(pv,prev))
print('TT följare 25/12 664 -> 1/1 663:',-1,'| 19/12 667')
print('IG följare 174 -> 173 (1/1), räckvidd 0 | FB 77, mediavisningar 0 | LI 62, visningar 0 (22/12: 1)')
pl={'W47':12,'W48':10,'W49':10,'W50':10,'W51':10,'W52':10,'W53':10}; print('planerat W47–W53',sum(pl.values()),'publicerat 9',f'{9/sum(pl.values())*100:.1f}%')
print('prislistan är',(run.date()-dt.date(2026,11,2)).days,'dagar gammal')
print('150 dagar före 2027-06-04..12:',[(dt.date(2027,6,d)-dt.timedelta(150)).isoformat() for d in (4,8,9,10,11,12)])
print('dagar 7/1 -> studenten 10/6',(dt.date(2027,6,10)-dt.date(2027,1,7)).days)
print([(dt.date(2027,1,d).strftime('%a %d')) for d in range(4,11)], dt.date(2027,1,4).isocalendar())
