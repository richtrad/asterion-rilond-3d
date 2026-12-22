# Pěší zastavení, záměr a sklon ve stupních, kladně vzhůru.
def at(group,rows):
 for name,x,y,u,v,p,*rest in rows:
  i=name if type(name)==int else None
  visit(tag(name),x,y,u,v,rest[0] if rest else (detail[i]['desc'] if i else ''),p,0,group)
at('Univerzita',[
 ('Univerzitní náměstí',547,1084,579,962,6,'Severní průčelí • škola a chrám Panny'),
 (40,596,981,596,937,17),('Pod kupolí Panny',596,948,596,925,11,'Tři podoby bohyně pod menšími kupolemi'),
 (44,599,1069,650,1069,17),('Chrámová loď Učence',636,1069,663,1069,9,'Socha z šedého kamene'),('Jižní ambit',617,1086,668,1086,5),
 (42,542,1136,542,1168,9),('Aula',542,1159,542,1170,8),
 (43,572,1179,606,1179,6),('Čítárna',597,1159,603,1170,8),
 (45,570,1201,570,1239,7),('Mezi kolejemi',567,1254,625,1254,4),
 (25,750,1227,750,1195,9),('U Tří kotlíků',768,1160,791,1162,4),
 (37,540,979,545,939,7),(38,505,898,536,872,8),(39,689,890,666,890,4),(41,673,875,684,850,12),
 ('Esteliny zahrady',599,877,624,858,5),
 (46,484,1149,484,1185,6),('Pod vinnou révou',485,1189,488,1199,1),
 (47,451,1054,451,1037,5),('Čajový dvůr',446,1054,442,1060,0),
 ('Branka Diaspory',504,1052,460,1052,3,'Zední branka ústí na náměstí.'),
 ('Přístaviště mágů',509,1344,467,1496,10,'B • přívoz na ostrov. Poloha ostrova je odhad.'),
 ('Laboratoř na ostrově',466,1531,466,1497,15,'U mola lze klávesou B přivolat přívoz.')])
at('Přístav a radnice',[
 ('Radniční náměstí',811,660,723,639,9,'Západní stranu uzavírá radnice.'),
 (26,756,647,720,646,14),(27,831,654.5,921,654.5,4),('V podloubí',835,619,850,619,3),
 (28,925,591,925,562,5),('Výčep Kiru',925,576,926,554,1),
 (29,925,490,925,512,6),(30,860,595,860,554,15),('Pokladna Gildy',850,550,847,544,3),
 (31,775,564,777,510,4),(32,728,565,704,566,9),(33,976,801,950,801,13),
 (14,995,797,1027,786,10),(15,1064,796,1064,817,4),
 ('U lodních jeřábů',782,302,814,240,7,'Námořní doky v ohbí řeky Y’b.'),
 ('Čelo mola',783,224,850,209,6),('U přídě plachetnice',871,225,851,209,11),
 (13,836,444,836,415,14),(11,965,505,1002,506,17),(12,1156,606,1156,554,15),
 (8,1159,378,1159,322,22),(9,1129,351,1091,324,13),(10,961,330,1006,306,15),
 ('Kamenný most',1315,613,1398,614,5,'Šest oblouků přes Duren a dlážděný průjezd pro povozy.'),
 ('Soutok',1335,604,1293,372,1)])
at('Starý Rilond',[
 (4,1417,639,1458,644,16),(5,1551,552,1531,505,14),(6,1651,562,1659,541,7),
 (7,1828,715,1841,692,6),('Jižní brána',1905,737,1875,718,12),
 ('Bílá ulice',1635,476,1693,280,6),('Pod pevností',1593,790,1593,841,25),
 (2,1593,864,1611,1015,12),('Stráž u brány',1593,810,1593,841,19),
 (1,1611,957,1611,1052,20),(3,1490,1049,1496,1105,6),('Mezi hradbami',1611,1008,1611,1052,24,'Průchod mezi dvěma pásy opevnění staré Citadely.')])
at('Ďolík a Konvent',[
 (16,1055,858,1055,893,15),('Mezi bazény',1055,889,1061,909,10),
 (17,1225,865,1198,865,4),('Od Rybářky',1231,862,1595,1036,8,'Pohled inspirovaný kresbou na s. 5 původní knihy.'),
 (18,1146,970,1170,970,5),('Hazard',1161,970,1171,975,2),
 ('Rytířské náměstí',1094,1249,1106,1344,11),
 (19,1063,1240,1063,1210,15),(20,1130,1275,1160,1275,15),(21,1172,1253,1175,1228,10),
 (22,1114,1293,1097,1344,17),(23,929,1340,930,1424,11),('Pod Zelanem',1076,1282,1057,1282,5),
 (24,1335,1476,1356,1449,4),('Řemeslnická čtvrť',890,931,893,1026,5)])
at('Za hradbami',[
 ('Pouštní brána',652,606,686,606,14),(34,628,505,606,505,5),(35,496,497,496,477,6),
 (36,625,741,599,698,7),('Krchov',347,847,398,805,6),('Kaple Mauril',405,825,398,805,12),
 ('Dřevěný most',723,292,699,132,4),('Zámostí',696,120,658,76,6),('Mlýnská lávka',382.49,150,396,259,3),
 ('Mezi mlýny',339,375,370,374,6),('Zemědělské usedlosti',683,-42,718,-115,4)])
for title,x,y,u,v,h,ta in [('Rilond ze zálivu',1268,-960,972,809,980,0),('Nad Citadelou',2027,1211,1471,918,334,18),('Přístav',712,24,927,541,194,5),('Ostrov a Konvent',524,1784,742,1090,288,10),('Nad univerzitou',399,1342,586,1020,174,3),('Kamenný most z jihu',1323,905,1341,609,91,7),('Východní břeh',1240,573,1576,922,132,34),('Mezi řekami',188,190,816,738,349,12),('Říční ostrov',107,467,460,298,136,4)]:
 visit(title,x,y,u,v,'',-degrees(atan2(h-ta,hypot(x-u,y-v))),h,'Nadhled')
assert set(detail)==set(range(1,48)),set(range(1,48))-set(detail)

at('Konvent • za mříží',[
 ('Vstup mezi palmami',930,1291,930,1318,20,'Písky proroctví s. 10–11 a kresba v původním vydání s. 8.'),
 ('Pod klenbou koleje',930,1311,929,1374,7,'Otevřený průjezd do vyklizeného areálu.'),
 ('Cvičiště',932,1363,916,1349,4,'Staré terče před západním křídlem.'),
 ('Zřícený krov',912,1338,894,1330,13,'Poškozené střešní vazby a sutiny na zápraží.'),
 ('Ve starých stájích',893,1365,891,1335,8,'Za stáními je řada průduchů.'),
 ('Prázdné žlaby',890,1350,882,1344,0),
 ('Sedlářské stojany',894,1351,898,1358,1),
 ('Sutiny jižní koleje',910,1422,892,1396,6),
 ('Provizorní tábor',899,1393,894,1389,0,'Návrh příležitostného úkrytu u zborcené zdi.'),
 ('Dvojlodí sýpek',931,1357,950,1400,16,'Jižní zastřešené křídlo podle plánu, využití je odhad.'),
 ('Pod překladem',933,1396,938,1423,12),
 ('Násypné komory',933,1410,932,1440,9),
 ('Schody na ochoz',949,1418,949,1437,15,'Rovně vzhůru po dřevěných stupních.'),
 ('Na nakládacím ochozu',949,1441,936,1436,4),
 ('Pod kladkou',938,1441,934,1437,14),
 ('Ze sýpky k průjezdu',945,1438,942,1393,-6),
 ('Podloubí zbrojnice',948,1363,956,1341,13),
 ('Zbrojnice',968,1349,968,1380,8,'Držáky vynesené do uliček mezi sloupy.'),
 ('Cvičné čepele',970,1367,974,1368,-1),
 ('Štíty na stojanu',964,1348,961,1350,0),
 ('Opuštěná kovadlina',964,1338,968,1341,4),
 ('Kované díly hrazení',1002,1347,997,1351,7),
 ('Pod konventem',873,1299,907,1309,10),
 ('Noliasovy zahrady',935,1262,946,1279,5)])
at('Citadela • nad útesem',[
 ('Opevnění od řeky',1392,1049,1465,1064,25,'Výška i vrstevnatost skály jsou rekonstrukcí.'),
 ('Na úpatí útesu',1407,995,1465,1046,26),
 ('Jižní suťové pole',1521,1263,1516,1150,19),
 ('Východní sráz',1836,1038,1726,1012,17),
 ('První loubí paláce',1496.4,1052,1496.3,1110,4),
 ('Vyhlídka nad Durenem',1461.5,1092,1225,944,-8,'Část vysoké západní kurtiny z prvního modelu nahradila terasa paláce.'),
 ('Pod pergolou',1477,1014,1478,1032,4),
 ('Z paláce do Ďolíku',1492,1063,1218,1012,-4),
 ('Balustráda',1465,1087,1460,1117,0),
 ('Nárožní věž',1482,1107,1474,1146,17)])
for title,x,y,u,v,h,ta in [('Konvent od jezera',836,1570,960,1357,149,28),('Jižní sráz',1333,1244,1530,1082,104,39),('Pohled do dvora',914,1418,935,1357,107,28),('Citadela přes Duren',1196,997,1545,1056,69,41)]:
 visit(title,x,y,u,v,'',-degrees(atan2(h-ta,hypot(x-u,y-v))),h,'Nadhled')

at('Knihovna • studovny',[
 ('Východní schodiště',616.5,1159.5,616.5,1168,23,'Vstup z ústřední haly do vyššího patra.'),
 ('Horní podesta',616.5,1168,618,1179,0,'Odtud do studovny nad bočním traktem.'),
 ('Ve východní studovně',618,1175,618,1185,3),
 ('Otevřený rukopis',618.6,1180,621.3,1181,-14,'Pulty pod okny s mříží, kalamář a pero.'),
 ('Západní schodiště',585.5,1159.5,585.5,1168,24),
 ('Galerie nad mudrci',586,1168,596,1164,-13)])
at('Konvent • Depozitura',[
 ('Předbraní Depozitury',1097,1280,1097,1314,17),
 ('Poničené opěráky',1121,1304,1152,1311,13),
 ('Pod věžičkami',1097,1300,1097,1313,30),
 ('Vyschlá nádrž',940,1261,947,1265,3),
 ('Stíny v alejích',964,1265,981,1265,3),
 ('Na vyhlídce pod palmami',877,1427,905,1396,8)])
at('Řeky a jezero',[
 ('U lešení na mostě',1316,620,1335,626,1,'Pracovní konstrukce a oprava líce jsou výtvarný návrh.'),
 ('Formani u mýtnice',1285,616,1293,618,0),
 ('Bedny u skladišť',802,304,819,294,3),
 ('Říční skladiště',1293,1458,1263,1454,6),
 ('K přívozu pod sluneční clonou',510,1363,510,1376,1,'B • přeplout k Laboratoři.'),
 ('Molo na ostrově',460,1431,460,1454,10,'B • zpátky na Jezerní ulici.'),
 ('Přístupová cesta na ostrově',460,1452,460,1497,25),
 ('Za ochrannými věžemi',498,1490,485,1512,14)])
at('Město • zblízka',[
 ('Před stájí posádky',1635,892,1644,885,0),
 ('Výstroj u severní brány',1590,845,1586,848,1),
 ('Podél vnitřní hradby',1621,987,1618,995,9),
 ('Hlídka u loubí',1488,1060,1494,1061,8),
 ('Předměstí u tržiště',648,526,645,548,4),
 ('Příjezd k Pouštní bráně',657,593,648,567,2),
 ('Řemeslnická křižovatka',806,1005,873,994,4),
 ('Večerní podniky Ďolíku',1111,1032,1145,1020,5),
 ('Do vilové čtvrti',1537,794,1515,735,6),
 ('Domky v Zámostí',696,7,740,17,5)])

at('Řemesla a lidé',[
 ('Vystavená sedla',795,1001,796,996,-3,'Písky proroctví s. 11 uvádějí prodej sedel, mečů, plášťů i sandálů. Polohy dílen jsou odhad.'),
 ('Stůl mečíře',808,1001,807,996,1),
 ('Pod barvířskou plachtou',818,1002,819,996,-2),
 ('Švec na nároží',836,1001,837,997,-4),
 ('U vetešníka',1100,1029,1101,1024,1),
 ('Kostky v Ďolíku',1114,1029,1113,1025,-6,'Volně přístupný herní stůl je nadsázka modelu. Hra je v Rilondu zakázaná.'),
 ('Vůně obilí',703,10,709,11,0),
 ('U svázaných snopů',720,14,718,4,-6),
 ('Obuvník na předměstí',642,524,636,525,0),
 ('Obchod s plátnem',461,1137,460,1131,0),
 ('Na břehu jezera',460,1439,474,1477,13),
 ('Říční mozaika',1483,1029,1483,1035,-15),
 ('Posezení nad proudem',1471,1021,1477,1023,1),
 ('Od řeky k obloukům',1463,1064,1498,1064,12,'Pohled přes terasu k průčelí paláce.')])
