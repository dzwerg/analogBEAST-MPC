# Render the WEB logo path and stepped filmstrip for the SDK touch skin.
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,radians
ink='#171819'
orange='#ff622e'
for page,sections in dict(OSC=['OSC 1','OSC 2','MIXER'],MIX=['LEVELS','SUB + OVERTONE','UNISON + GLIDE'],FILTER=['FILTER','DRIVE','FILTER ENV'],MOD=['ROUTE 1','ROUTE 2'],AMP=['AMP ENV','OUTPUT']).items():
    im=Image.new('RGB',(1280,628),ink)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((7,7,1272,620),14,'#f2f1eb')
    for i,section in enumerate(sections):
        y=154+151*i
        d.line((32,y,1248,y),fill='#b9b8b2',width=2)
    d.polygon([(38+x*1.6,516+y*1.6) for x,y in [(0,22),(9,10),(9,22),(24,0),(24,15),(36,2),(36,18),(50,6),(50,18),(33,38),(33,23),(20,40),(20,24),(6,39),(6,26),(0,33)]],orange)
    def label(x,y,t,size,color=ink):
        d.text((x,y),t,font=ImageFont.truetype('DejaVuSans-Bold.ttf',size),fill=color,anchor='lm')
    label(132,548,'ANALOGBEAST',44)
    label(536,550,'/   '+page,26,'#bf3c0e')
    label(952,550,'MPC    •    6 VOICES',23)
    im.save('assets/'+page+'.png')
strip=Image.new('RGBA',(77,77*127))
for i in range(127):
    im=Image.new('RGBA',(308,308))
    d=ImageDraw.Draw(im)
    a=135+270*i/126
    def point(theta,r):
        return (154+r*cos(radians(theta)),154+r*sin(radians(theta)))
    d.arc((6,6,302,302),135,405,'#b3b2ac',12)
    d.arc((6,6,302,302),135,a,orange,13)
    d.ellipse((34,39,274,279),'#141516')
    for j in range(0,360,4):d.line([point(j,99),point(j,118)],'#494a4b',4)
    for r in range(102,0,-1):
        v=36+r//5
        d.ellipse((154-r,154-r,154+r,154+r),(v,v+1,v+2))
    d.line([point(a,24),point(a,108)],'#fffcf0',14)
    strip.paste(im.resize((77,77),Image.Resampling.LANCZOS),(0,i*77))
strip.save('assets/dial.png')
# A light inactive face keeps dark choice labels readable.
for n,width in [(3,77),(4,56)]:
    im=Image.new('RGBA',(width,56))
    ImageDraw.Draw(im).rounded_rectangle((1,1,width-2,54),7,'#deddd7',ink,2)
    im.save(f'assets/seg{n}_off.png')
