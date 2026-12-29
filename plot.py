from PIL import Image,ImageDraw,ImageFont
from check import A,P,mass,STAR
for es in (True,False):
 def tr(a,b):return a if es else b
 def fmt(v):return f'{v:.2f}'.replace('.',tr(',','.'))
 im=Image.new('RGB',(1600,1000),'#0B1929')
 d=ImageDraw.Draw(im)
 white='#F9F5EC'; pale='#B6CDDF'; gold='#FFCA72'; mint='#64E2CC'
 def txt(x,y,s,size=32,c=white,b=False,anchor='lm'):
    try: f=ImageFont.truetype('segoeui'+('b' if b else '')+'.ttf',size)
    except OSError: f=ImageFont.load_default(size=size)
    box=d.textbbox((x,y),s,font=f,anchor=anchor)
    if box[2] >= 1600: return txt(x,y,s,size-1,c,b,anchor)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
 txt(82,73,'K2-285    /    '+tr('PRUEBA DE KEPLER','KEPLER CHECK'),29,mint,True)
 txt(82,162,tr('Una estrella, cuatro masas distintas','One star, four different masses'),72,white,True)
 txt(85,242,tr('Masa de la estrella que implica la órbita publicada de cada planeta, en masas solares.','Stellar mass implied by each planet’s published orbit, in solar masses.'),34,pale)
 x=lambda v:260+v*310
 for j in range(5):
    u=x(j)
    d.line((u,373,u,805),'#2A4157',2)
    txt(u,840,str(j),30,pale,False,'mm')
 u=x(STAR)
 txt(u,329,tr('Masa publicada  0,83','Reported mass  0.83'),32,gold,True,'mm')
 for i,(l,a,p) in enumerate(zip('bcde',A,P)):
    v=mass(a,p);y=437+103*i
    txt(89,y,'K2-285 '+l,33,white,True)
    d.rounded_rectangle((260,y-13,x(v),y+13),12,mint)
    txt(max(x(v)+24,u+25),y-3,fmt(v),39,white,True)
 for y in range(367,802,20):d.line((u,y,u,y+11),gold,5)
 d.line((84,893,1516,893),'#385068',2)
 txt(84,940,tr('Pallé et al. (2019)  ·  Tablas 2 y A.1  ·  Cálculo propio con periodos y semiejes mayores.','Pallé et al. (2019)  ·  Tables 2 and A.1  ·  My calculation from periods and semimajor axes.'),28,pale)
 im.save('K2-285-'+tr('ES','EN')+'.png')

