import statistics as st, datetime as dt
from zoneinfo import ZoneInfo
UTC=ZoneInfo('UTC'); SE=ZoneInfo('Europe/Stockholm')
def t(s): return dt.datetime.strptime(s,'%Y%m%d%H%M%S').replace(tzinfo=UTC).astimezone(SE)
run=dt.datetime(2026,12,12,9,0,tzinfo=SE); w0=dt.datetime(2026,12,5,0,0,tzinfo=SE); w8=run-dt.timedelta(weeks=8)
# Metricool TikTok posts, hämtat 12/12 (time, id, views, likes, comments, shares, reach)
tk=[("20261129170952","W48-04 Topp/flopp",638,5,0,0,541),("20261129090315","W48-03 Studietips",616,19,0,1,556),
("20261127171210","W48-01 Gissa staden",1807,15,0,0,1527),("20261117170713","W46-02 POV kassören",624,9,0,2,558),
("20261116171118","W46-01 Äldsta",2006,14,1,1,1792),("20261115170753","W46-03 Studietips",515,7,0,0,422),
("20261114170753","W46-04 Rankning",639,4,0,0,556),("20261108170335","W45-03 Rankning",300,1,0,0,278),
("20261105110322","W45-04 POV nov",1385,36,0,3,1170),("20261103171136","W45-01 Slott",11082,113,4,10,9660),
("20261014074513","tt 14/10",10530,200,3,17,9082),("20261012062143","tt 12/10",12856,145,0,39,10861),
("20261010070613","tt 10/10",28176,419,9,90,23133)]
win=[r for r in tk if t(r[0])>=w8]
base=st.median([r[2] for r in win]); print('8w från',w8.date(),'n=',len(win),'median',base)
for r in tk[:10]: print(f"{r[1]:20} views {r[2]:6} idx {r[2]/base:.2f}")
print('TikTok inlägg 5–11/12:',len([r for r in tk if t(r[0])>=w0]))
print('Dagar sedan senaste TikTok:',(run-t(tk[0][0])).days)
# account evolution (followers, newFollowers, profileViews, videoViews)
ev={'1128':(668,14,1995),'1129':(668,6,1638),'1130':(668,22,1225),'1201':(668,9,682),'1202':(668,7,507),'1203':(669,5,414),'1204':(669,7,497),
'1205':(669,9,537),'1206':(669,8,514),'1207':(669,2,378),'1208':(667,5,358),'1209':(667,4,356),'1210':(667,4,243),'1211':(667,None,None)}
cur=['1205','1206','1207','1208','1209','1210','1211']; prev=['1128','1129','1130','1201','1202','1203','1204']
S=lambda ks,i: sum(ev[k][i] for k in ks if ev[k][i] is not None)
print('TT videovisningar cur',S(cur,2),'prev',S(prev,2),f"{(S(cur,2)/S(prev,2)-1)*100:.1f}%",'profil',S(cur,1),S(prev,1),'följare',ev['1204'][0],'->',ev['1211'][0])
print('TT per dag 28/11 -> 10/12', ev['1128'][2],'->',ev['1210'][2], f"{(ev['1210'][2]/ev['1128'][2]-1)*100:.0f}%")
ig={'1128':(175,37,127),'1129':(175,109,135),'1130':(175,24,39),'1201':(175,1,1),'1202':(175,2,2),'1203':(175,6,10),'1204':(175,3,10),
'1205':(175,7,14),'1206':(175,3,10),'1207':(175,3,4),'1208':(175,3,6),'1209':(174,0,None),'1210':(174,1,3),'1211':(174,1,1)}
Si=lambda ks,i: sum(ig[k][i] for k in ks if ig[k][i] is not None)
print('IG räckvidd cur',Si(cur,1),'prev',Si(prev,1),'visn',Si(cur,2),Si(prev,2),'följare',ig['1204'][0],'->',ig['1211'][0])
fb={'1128':9,'1129':2,'1130':0,'1201':0,'1202':0,'1203':0,'1204':0,'1205':0,'1206':9,'1207':0,'1208':0,'1209':0,'1210':0,'1211':0}
print('FB mediavisn cur',sum(fb[k] for k in cur),'prev',sum(fb[k] for k in prev),'följare 76 -> 77')
li={'1130':29,'1202':6,'1203':4,'1205':2,'1206':1,'1208':3}
print('LI visn cur',sum(v for k,v in li.items() if k in cur),'prev',sum(v for k,v in li.items() if k in prev),'följare 62->62')
# IG reels refresh (reach) and median
reels=[("W48-03",133),("W48-05",45),("W46-05",32),("W46-03",130),("W45-07",69),("W45-05",173)]
print('IG reels median reach', st.median([r[1] for r in reels]))
stud=[173,130,133]; print('IG studietips snitt',st.mean(stud), 'idx vs 83', round(st.mean(stud)/83,2))
li_posts=[("W48-08 bild",45,2),("W46-07 PDF",58,4),("W45-06 PDF",86,49),("W45-08 bild",109,6)]
for n,i,c in li_posts: print(n,'impr',i,'klick',c,f"{c/i*100:.1f}%")
pdf=(49+4)/(86+58); img=(2+6)/(45+109); print(f'LI CTR PDF {pdf*100:.1f}% bild {img*100:.1f}%')
# Production since W47
planned={'W47':12,'W48':10,'W49':10,'W50':10}; published={'W47':0,'W48':9,'W49':0,'W50':0}
print('planerat W47–W50',sum(planned.values()),'publicerat',sum(published.values()))
# W51 mix
posts=[('01','TT','R','Skolliv'),('02','TT','R','Skolliv'),('03','IG','K','Förtjänsten'),('04','TT','E','Säljtips'),('04','IG','E','Säljtips'),
('05','TT','R','Skolliv'),('05','IG','R','Skolliv'),('06','LI','F','Grupperna'),('07','FB','E','Säljtips'),('08','FB','K','Produkterna')]
from collections import Counter
n=len(posts); print('W51 inlägg',n, {k:f"{v/n*100:.0f}%" for k,v in Counter(p[2] for p in posts).items()}, Counter(p[3] for p in posts), Counter(p[1] for p in posts))
print('K1 25*8 =',25*8)
