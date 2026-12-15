"""Draw Midnight Linux. Run with Python 3.10+, Pillow 10+, NumPy.
One pixel grid, integer perspective planes and a shared GIF palette.
"""
from pathlib import Path
from math import sin, cos, pi
import random
import numpy as np
from PIL import Image, ImageDraw, ImageColor

OUT = Path(__file__).resolve().parents[2] / 'assets'
W, H = 480,160
Y,X = np.indices((H,W))
ink='080d20'
jade='6df5cc'
ice='87e6ff'
peach='ffbb8c'
violet='b294ff'
def rgb(c): return ImageColor.getrgb('#'+c)
def r(x,y,w,h,c):
    if h>0 and w>0:d.rectangle((x,y,x+w-1,y+h-1),'#'+c)
def l(c,*p):d.line(p,'#'+c)
def p(c,*v):d.polygon(v,'#'+c)
def e(x,y,a,b,c):d.ellipse((x-a,y-b,x+a,y+b),'#'+c)
def glow(x,y,w,h,color,power):
    light=np.exp(-((X-x)/w)**2-((Y-y)/h)**2)
    return light[:,:,None]*np.array(rgb(color))*power

def city():
    global im,d
    rng=random.Random(84)
    R=rng.randrange
    sky=np.array([16,18,60])+np.minimum(Y,65)[:,:,None]*[1.45,.65,2.2]
    sky+=glow(87,30,45,34,'46c7ff',.55)
    im=Image.fromarray(np.clip(sky,0,255).astype('uint8'))
    d=ImageDraw.Draw(im)
    for i in range(120):
        r(R(260),R(52),1,1,rng.choice(['928ce9','cfeaff','626ac5']))
    e(87,27,12,12,'77acff')
    e(87,27,11,11,'b2dcff')
    e(87,27,10,10,'e2fbff')
    for x,y in [(80,28),(87,32),(91,20),(83,22)]:
        r(x,y,3,1,'c9edff')
    for i in range(35):
        x,y=R(260),R(21,56)
        for j in range(6):
            r(x+R(-10,11),y+R(4),R(4,23),1,'8d92ec' if x<112 else '685ebb')
    lights=[]
    for level,(start,wall,side,edge) in enumerate([(33,'46458d','5654ac','857fe2'),(47,'282969','393d88','697fdd'),(68,'161941','222e65','376bc9'),(97,'0c122f','172249','30488f')]):
        x=-8
        while x<265:
            w=R(9,18)+level*4
            y=start+R(-12,17)
            if x<100 and x+w>71 and level==0:y=max(y,44)
            if R(2):
                a=R(5,22)
                r(x+5,y-a,1,a,wall)
                r(x+5,y-a,1,1,'ff8eab')
                r(x+2,y-4,w//2,4,wall)
            r(x,y,w,140,wall)
            r(x,y,w//3,140,side)
            r(x,y,w,1,edge)
            if R(3)==0:r(x+1,y,1,18,rng.choice(['47bcfc','e56eeb']))
            for j in range(y+3,142,4):
                for k in range(x+2,x+w-2,4):
                    if R(3)==0:
                        c=rng.choice([edge,edge,'7bbff9','db80e3','ffc991'])
                        r(k,j,2,1,c)
                        if R(8)==0:lights.append((k,j,c))
            x+=w+R(1,4)
    return im.copy(),lights

def plant(x,y,h):
    rng=random.Random(x)
    for i in range(14):
        dx=rng.randrange(-h//2,h//2)
        dy=rng.randrange(h//3,h)
        a=x+dx
        b=y-dy
        l('146169',x,y,a,b)
        p(rng.choice(['115052','188178','145569','1a394e']),a,b,a+3,b+8,a,b+12,a-4,b+5)
        l('47d3ae' if i%3==0 else '26838a',a,b,a-3,b+5,a-2,b+7)
    p('21233e',x-9,y,x+9,y,x+6,y+13,x-6,y+13)
    r(x-9,y,18,3,'655882')
    r(x-6,y+3,3,9,'494371')
    r(x-9,y,17,1,'ac91dc')

def books(x,y,n):
    rng=random.Random(x)
    for j in range(n):
        a=rng.randrange(3,7)
        h=rng.randrange(11,24)
        r(x,y-h,a-1,h,rng.choice(['284674','3d3169','683a66','24616d','2e3970']))
        r(x,y-h+2,a-1,1,'856fac')
        r(x+1,y-4,1,2,'afb1d1')
        x+=a
        y+=a//3

def screen(x,y,w,slope,kind,t):
    def q(a,b):return x+a,y+b+round(a*slope)
    def line(col,a,b,u,v):l(col,*q(a,b),*q(u,v))
    def bar(col,a,b,n):line(col,a,b,a+n-1,b)
    u,v=q(w//2,43)
    p('0c0c1e',u-14,v+9,u,v+4,u+14,v+9,u,v+13)
    r(u-3,v,7,9,'14112d')
    r(u-2,v,2,8,'42537c')
    for k,c in [(0,'6074ad'),(1,'070a18'),(3,'0b1832'),(4,'091227')]:
        p(c,*q(k,k),*q(w-k,k),*q(w-k,44-k),*q(k,44-k))
    bar('24345a',4,4,w-7)
    for i,c in enumerate(['ff7898',peach,jade]):bar(c,5+i*3,4,2)
    bar(jade,w-7,42,2)
    if kind==0:
        for i,n in enumerate([18,29,19,34,12,26,17]):
            b=9+i*4
            bar(jade,6,b,3)
            bar('76a4dc',11,b,n)
            bar('4d9eae',13,b+1,n//2)
        bar(jade,6,37,4)
        if t%1<.5:bar(jade,12,37,3)
        # Tiny terminal glyph
        line(ice,46,11,49,14)
        line(ice,49,14,46,17)
        bar(ice,51,17,5)
    elif kind==1:
        nodes=[[(9+i*13,22+(j-(n-1)/2)*8) for j in range(n)] for i,n in enumerate([2,4,5,4,2])]
        for i,group in enumerate(nodes[:-1]):
            for j,(a,b) in enumerate(group):
                for k,(u,v) in enumerate(nodes[i+1]):
                    line('263d76' if j%2 else '453773',a,b,u,v)
                    f=(t*.8-i*.25)%1
                    if f<.25 and (j+k)%2==0:
                        r(*q(round(a+4*f*(u-a)),round(b+4*f*(v-b))),2,1,'fff0fb')
        for i,group in enumerate(nodes):
            for a,b in group:
                e(*q(a,b),2,2,'225181' if i%2 else '6a45bc')
                e(*q(a,b),1,1,ice if i%2 else 'ceaeff')
        bar('3077a8',8,39,52)
        bar(jade,8,39,int((t*.4%1)*52))
    else:
        for b in range(8,39):
            row=(b+int(4*t))%40
            if row%4:continue
            rng=random.Random(row)
            a=11+row%12
            bar('455984',5,b,3)
            for c in [violet,jade,peach,ice]:
                n=rng.randrange(3,11)
                bar(c,a,b,n)
                a+=n+2
        for i in range(14):bar('456794',57,8+i*2,2+i%4)

def scene(t):
    global im,d
    im=sky.copy()
    d=ImageDraw.Draw(im)
    rng=random.Random(101)
    for i,(x,y,c) in enumerate(lights):
        if sin(t*pi*.4+i)>.4:r(x,y,2,1,'262855')
    for i in range(200):
        y=(rng.randrange(160)+int(t*16*(2+i%3)))%160
        x=(rng.randrange(275)-y//4)
        l(['678fda','4c69ab','8dacf4'][i%3],x,y,x-1,y+3+i%3)
    for x in [14,131,205]:
        r(x,0,7,160,ink)
        r(x+6,0,1,160,'3957a1')
        r(x,0,1,160,'7258ba')
    p(ink,0,29,244,-54,244,-50,0,33)
    p('11132a',0,140,274,38,480,88,480,160,0,160)
    p('2f2858',0,144,270,44,270,67,0,166)
    for i in range(26):
        x=rng.randrange(184)
        y=149-int(x*.37)+rng.randrange(9)
        l('483c7c',x,y,x+9,y-3)
    l('89aaff',0,142,265,43)
    l('141936',0,158,265,59)
    p('171634',271,0,480,0,480,112,271,42)
    for i in range(276,480,16):r(i,0,1,80,'201d41')
    books(377,12,20)
    p('0a0c20',367,9,480,45,480,54,367,18)
    l('8055ba',367,12,480,48)
    l('cd79fa',367,17,480,53)
    books(409,62,13)
    p('090e21',403,60,480,86,480,91,403,65)
    l('4c467d',403,60,480,86)
    plant(461,87,42)
    plant(36,122,65)
    plant(56,125,28)
    # Desk, bevel and reflected light
    p('090c1f',130,91,289,130,442,103,442,160,130,160)
    p('352354',129,92,272,42,442,103,294,158)
    p('483068',141,92,273,44,435,103,294,154)
    p('313563',156,92,267,48,391,94,263,137)
    for i in range(55):
        x=rng.randrange(150,397)
        y=95+round((x-278)*.36)+rng.randrange(-13,14)
        if x<214:y+=38
        l('49407b',x,y,x+10,y-3)
    l('b98aff',129,92,294,158,442,103)
    l('6641ae',129,96,294,162,442,107)
    screen(158,44,62,-.33,0,t)
    screen(226,12,71,0,1,t)
    screen(302,15,66,.34,2,t)
    # PC tower with two illuminated fans
    p('101026',376,48,394,41,425,51,425,95,406,103,376,93)
    p('2e2850',376,48,394,41,425,51,406,58)
    p('1b1b40',378,52,403,60,403,99,378,91)
    for i in range(4):l('7357ba',381+i*4,60+i,381+i*4,72+i)
    l('8c62ff',379,77,402,85)
    for y in (66,84):
        e(415,y,7,8,'9360df')
        e(415,y,6,7,'55ccff')
        e(415,y,5,6,'141633')
        e(415,y,2,2,'574a90')
    # Keyboard and mouse
    p(ink,234,92,266,80,327,101,296,114)
    for i in range(5):
        for j in range(13):
            x,y=266+4*j-5*i,83+round(1.4*j+2*i)
            r(x,y,3,2,['4ea7d8','865ae1','d46cc8'][int(j/5+t*.3)%3])
            r(x,y,3,1,'33416b')
    e(320,115,7,4,ink)
    l(ice,319,113,322,112)
    # Ceramic cup
    e(354,108,15,5,'231f40')
    e(363,100,4,5,'d68780')
    e(363,100,2,3,'402e57')
    r(346,94,15,13,'b95c64')
    r(346,94,4,12,'f59974')
    e(353,106,7,2,'ba5964')
    e(353,94,7,3,'ffcc98')
    e(353,94,6,2,'4a2c44')
    for i in range(14):
        h=(i+int(t*7))%14
        if h<10:r(353+round(2*sin(i*pi/7+t*pi*.4)),89-h,2,1,'b9a0cb' if h<6 else '766ea4')
    # Developer silhouette, hair and headset
    p('955068',217,67,243,72,238,94,211,85)
    e(230,58,20,23,'ba6367')
    p('f2a275',245,50,249,53,253,64,250,65,248,75,240,76,237,57)
    l(ice,247,54,250,61,253,64,250,65)
    l(ink,239,56,252,55,250,62,247,62)
    l(ice,245,57,249,56)
    p('100f23',207,70,203,55,200,54,204,46,201,46,209,38,208,35,216,35,225,28,226,31,235,29,245,34,253,34,250,38,255,43,249,49,240,48,237,60,229,66,222,77,212,76)
    l('7763bd',202,46,210,38,219,36,226,31,235,30,245,35)
    l(ice,234,30,244,35,251,35,249,38,254,43,249,48)
    for i in range(22):
        x,y=rng.randrange(210,237),rng.randrange(39,62)
        l('242042',x,y,x-4,y+4)
    l('49447a',211,38,224,36,233,44,235,58)
    l('8874c9',213,37,224,35,234,44,236,58)
    e(234,62,9,11,ink)
    e(235,62,7,9,'4a417b')
    e(235,62,5,7,'48d1ee')
    e(235,62,4,6,'142243')
    # Hands and hoodie
    for i in range(2):
        a=268+21*i
        b=89+10*i-(int(t*8+i)%2 if t%5<2 else 0)
        p('d27b71',a-20,b+7,a,b-5,a+7,b-4,a+11,b,a+2,b-1,a-12,b+10)
        l('ffd19d',a-5,b-2,a,b-5,a+7,b-4,a+11,b)
    p('262158',184,150,185,100,202,83,205,75,226,76,248,85,264,106,278,99,285,110,263,124,251,122,249,160)
    p('42418a',236,88,246,85,264,106,277,99,282,105,259,115,254,107)
    l('7fc9ff',228,77,247,85,264,106,277,99,282,105)
    l('6056b9',245,99,256,116,269,113)
    p('383071',189,89,194,77,216,72,242,84,225,104)
    l('8776ec',190,87,194,77,216,72,235,81)
    # Chair
    p('0a0a1b',160,160,158,125,164,119,159,90,164,84,200,91,208,99,212,123,230,138,234,160)
    p('1d1a37',162,91,167,87,198,94,204,101,208,122,169,115)
    l('7654b5',159,90,164,84,201,91,208,99,212,123,230,138)
    l('36305a',165,124,201,131,214,146,215,160)
    # Sleeping ginger cat on the windowsill
    p('292047',55,123,132,97,163,113,89,139)
    p('151126',55,123,89,139,163,113,163,118,89,144,55,128)
    l('6957a2',55,123,89,139,163,113)
    e(102,123,32,6,'16162e')
    h=round(sin(t*pi*.8)*.7)
    e(106,111,20,12+h,'bc6165')
    e(109,110,17,11+h,'ea885f')
    for x in (104,111,118):
        l('ac5059',x,101-h,x+2,106-h,x+2,110-h)
    p('f5a86a',75,114,75,101,83,107,90,106,97,100,96,116)
    e(86,115,11,8,'f8ae73')
    e(85,119,7,4,'ffe2a7')
    for x in (78,88):l('512946',x,114,x+2,115,x+4,114)
    r(84,117,2,1,'a15055')
    e(97,122,5,2,'ffe2a7')
    for i in range(30):
        a=max(0,sin(t*pi*.4))
        e(123+i,116+int(6*sin(i*.14)-a*9*(i/29)**3),3,3,'ffbf80' if i>24 else ('a65356' if i%9<4 else 'e47b5b'))
    return im

sky,lights=city()
blue=glow(259,52,82,51,'1b7cff',.32)
purple=glow(410,51,65,48,'8735dc',.26)
def frame(t):
    a=np.array(scene(t),dtype=float)+blue*(1+.09*sin(t*pi*.6))+purple
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    still=frame(0)
    still.resize((960,320),0).save(OUT/'workspace-static.png',optimize=True)
    palette=still.quantize(256)
    frames=[frame(i/12.5).quantize(palette=palette,dither=0).resize((960,320),0) for i in range(125)]
    frames[0].save(OUT/'workspace.gif',save_all=True,append_images=frames[1:],duration=80,loop=0,disposal=1,optimize=True)
