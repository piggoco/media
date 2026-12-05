import statistics as st, datetime as dt
from zoneinfo import ZoneInfo
UTC=ZoneInfo('UTC'); SE=ZoneInfo('Europe/Stockholm')
def t(s): return dt.datetime.strptime(s,'%Y%m%d%H%M%S').replace(tzinfo=UTC).astimezone(SE)
# TikTok rows: time, views, likes, comments, shares, reach, avgwatch, fullwatch
tk=[("20261129170952","W48-04 Topp/flopp studenten",619,5,0,0,526),
("20261129090315","W48-03 Studietips provvecka",596,19,0,1,537),
("20261127171210","W48-01 Gissa staden",1779,15,0,0,1508),
("20261117170713","W46-02 POV kassören",610,9,0,2,549),
("20261116171118","W46-01 Äldsta skolorna",1895,14,1,1,1706),
("20261115170753","W46-03 Studietips orken",504,7,0,0,415),
("20261114170753","W46-04 Rankning lärare",618,4,0,0,541),
("20261108170335","W45-03 Rankning släkten",295,1,0,0,276),
("20261105110322","W45-04 POV november",1378,36,0,3,1165),
("20261103171136","W45-01 Slott",10778,111,4,10,9352),
("20261014074513","tt 14/10",10502,200,3,17,9068),
("20261012062143","tt 12/10",12783,143,0,39,10790),
("20261010070613","tt 10/10",28062,417,9,90,23065),
("20261009045202","tt 9/10",15959,176,1,11,13417)]
run=dt.datetime(2026,12,5,9,0,tzinfo=SE)
w0=dt.datetime(2026,11,28,0,0,tzinfo=SE); w8=run-dt.timedelta(weeks=8)
mature=[r for r in tk if t(r[0])>=w8 and run-t(r[0])>dt.timedelta(hours=48)]
base=st.median([r[2] for r in mature]); print('8w window from',w8.date(),'n=',len(mature),'median views',base)
nov=[r for r in tk if t(r[0]).month==11]; print('Nov+ median', st.median([r[2] for r in nov]), len(nov))
print('\nTikTok posts (all since 3/11):')
for r in tk[:10]:
    eng=(r[3]+r[4]+r[5])/r[6]*100
    print(f"{t(r[0]):%d/%m %H.%M} {r[1]:28} views {r[2]:6} reach {r[6]:5} eng {eng:.2f}% index {r[2]/base:.2f}")
# Skol-slideshow last 3: W45-01? sequence W46-01, W48-01
for name in ("W46-01","W48-01","W45-01"):
    r=[x for x in tk if x[1].startswith(name)][0]; print(name,'index',round(r[2]/base,2))
# week totals
wk=[r for r in tk if w0<=t(r[0])<run]
print('\nTikTok this week posts',len(wk),'views',sum(r[2] for r in wk))
# Account evolution
tkev={'1121':(669,23,1637),'1122':(669,25,1264),'1123':(669,14,893),'1124':(669,19,874),'1125':(668,9,612),'1126':(668,4,621),'1127':(668,16,1411),
'1128':(668,14,1995),'1129':(668,6,1638),'1130':(668,22,1225),'1201':(668,9,682),'1202':(668,7,507),'1203':(669,5,414),'1204':(669,None,None)}
def s(d,keys,i): return sum(d[k][i] for k in keys if d[k][i] is not None)
prev=['1121','1122','1123','1124','1125','1126','1127']; cur=['1128','1129','1130','1201','1202','1203','1204']
print('TT video views cur',s(tkev,cur,2),'prev',s(tkev,prev,2),'profile',s(tkev,cur,1),'prev',s(tkev,prev,1),'followers',tkev['1127'][0],'->',tkev['1204'][0])
igev={'1121':(176,3,3),'1122':(176,3,2),'1123':(176,3,7),'1124':(176,3,4),'1125':(176,3,8),'1126':(176,1,5),'1127':(175,37,51),'1128':(175,37,127),'1129':(175,109,135),'1130':(175,24,39),'1201':(175,1,1),'1202':(175,2,2),'1203':(175,6,10),'1204':(175,3,7)}
print('IG reach(daily sum) cur',s(igev,cur,1),'prev',s(igev,prev,1),'views',s(igev,cur,2),s(igev,prev,2),'followers',igev['1127'][0],'->',igev['1204'][0])
fbev={'1121':0,'1122':3,'1123':1,'1124':0,'1125':0,'1126':1,'1127':6,'1128':9,'1129':2,'1130':0,'1201':0,'1202':0,'1203':0,'1204':0}
print('FB media views cur',sum(fbev[k] for k in cur),'prev',sum(fbev[k] for k in prev),'followers 76->76')
# IG posts in window
ig=[("20261129090712","W48-03 reel studietips",129,150,3,0,0,93.8),("20261127170423","W48-05 reel Black Friday",41,64,1,0,0,89.1),("20261128090613","W48-07 karusell säljtips",52,155,1,0,0,None)]
for r in ig: print(f"IG {t(r[0]):%d/%m %H.%M} {r[1]} reach {r[2]} views {r[3]} inter {r[4]} eng {r[4]/r[2]*100:.1f}% idx(÷83) {r[2]/83:.2f} skip {r[7]}")
ig_reach_nov=[172,130,126,129,41,32,69,52,97,61,117]  # reels+feed Nov (incl latest)
print('IG median reach Nov-Dec posts', st.median([172,130,129,41,32,69,52,97,61,117]))
fb=[("20261128170619","W48-06 räkneexempel",6,10,0),("20261127183215","W48-05 Black Friday",3,6,0)]
for r in fb: print(f"FB {t(r[0]):%d/%m %H.%M} {r[1]} reach {r[2]} impr {r[3]} interactions {r[4]}")
li=[("20261130063047","W48-08 påstående",39,2,1,1,0),("20261116063051","W46-07 PDF",58,4,2,1,0),("20261105063046","W45-06 PDF",86,49,2,1,0),("20261103063048","W45-08 bild",109,6,3,1,0)]
for r in li: print(f"LI {t(r[0]):%d/%m %H.%M} {r[1]} impr {r[2]} clicks {r[3]} ctr {r[3]/r[2]*100:.1f}% reactions {r[4]}")
print('LI clicks pdf vs image', (49+4)/(86+58)*100, (6+2)/(109+39)*100)
