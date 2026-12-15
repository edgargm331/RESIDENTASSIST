from html import escape
import math,pathlib,json,textwrap
p=pathlib.Path('apps/study/galeria')
ink='#12252f'
bg='#102630'
panel='#1a3843'
soft='#395661'
aqua='#73e1c5'
gold='#ffcd79'
red='#ff9e89'
white='#fff9e9'
muted='#c9dbe0'
skin='#efbd94'
shade='#c58c69'
dark='#6c4839'
blue='#88c6ff'
def text(x,y,s,size=30,c=white,b=600,align="start"):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{b}" text-anchor="{align}">{escape(str(s))}</text>'
def center(x,y,s,size=30,c=white,b=600):return text(x,y,s,size,c,b,"middle")
def path(d,c=muted,w=3,fill='none',attr=''):
 return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {attr}/>'
def circle(x,y,r,c,b='none',w=2):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{b}" stroke-width="{w}"/>'
def rect(x,y,ww,h,c=panel,r=17,b='none',w=2):
 return f'<rect x="{x}" y="{y}" width="{ww}" height="{h}" rx="{r}" fill="{c}" stroke="{b}" stroke-width="{w}"/>'
def arrow(x,y,x2,y2,c=aqua,w=4,head=15):
 ang=math.degrees(math.atan2(y2-y,x2-x))
 return path(f'M{x} {y}L{x2} {y2}',c,w)+f'<path transform="translate({x2} {y2}) rotate({ang})" fill="{c}" d="M2 0 L-{head} -{head*.57} L-{head} {head*.57}Z"/>'
def tag(x,y,s,ww,c=aqua,size=26):return rect(x,y,ww,50,c,14)+center(x+ww/2,y+34,s,size,ink,700)
def pin(x,y,X,Y,c=gold):return path(f'M{x} {y} L{X} {Y}',c,3)+circle(x,y,7,c,ink,2)
def block(x,y,ww,h,lines,c=panel,fg=white,size=27):
 return rect(x,y,ww,h,c,16)+''.join(center(x+ww/2,y+h/2+(j-(len(lines)-1)/2)*1.18*size+size*.33,l,size,fg) for j,l in enumerate(lines))
def head(title):return text(34,53,title,34,white,700)+path('M34 77H806',soft,2)
def plate(name,h,alt='',title=''):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 536" font-family="Arial, sans-serif" role="img"><title>{escape(alt or title or name)}</title>'+rect(0,0,840,536,bg,0)+(head(title) if title else '')+h+'</svg>\n'
 (p/(name+'.svg')).write_bytes(svg.encode())
def branch(name,title,q,yes,no,out1,out2):
 h=block(92,95,656,83,q,panel,white,30)
 for x,v,lines,tail,c in [(218,'Sí',yes,out1,red),(622,'No',no,out2,aqua)]:
  h+=arrow(x,180,x,253,c)+tag(x+15,192,v,66,c,25)
  h+=block(x-185,256,370,93,lines,c,ink,26)+arrow(x,354,x,395,c)+block(x-185,402,370,104,tail,panel,white,25)
 plate(name,h,title=title)
def sequence(name,title,rows):
 h=''
 for i,(label,words) in enumerate(rows):
  y=92+i*int(426/len(rows)); hei=int(426/len(rows))-13
  h+=rect(28,y,784,hei,panel,16)+circle(72,y+hei/2,24,aqua)+center(72,y+hei/2+9,str(i+1),27,ink)
  h+=text(115,y+hei*.5-8,label,28,gold)+text(115,y+hei*.5+27,words,25,white,500)
  if i<len(rows)-1:h+=arrow(72,y+hei-4,72,y+hei+16,aqua,3,11)
 plate(name,h,title=title)

def compare(name,title,cols,foot=None):
 h=''
 for i,(a,fields) in enumerate(cols):
  x=27+402*i
  c=gold if i==0 else aqua
  h+=rect(x,98,382,365 if foot else 407,panel,18)+block(x,98,382,78,a.split('|'),c,ink,28)
  lines=fields
  dy=(264 if foot else 307)/len(lines)
  for j,L in enumerate(lines):
   parts=L.split('|')
   y=178+dy*(j+.5)
   for k,l in enumerate(parts):
    h+=center(x+191,y+9+(k-(len(parts)-1)/2)*30,l,25,white,500)
   if j+1<len(lines):h+=path(f'M{x+26} {178+dy*(j+1)}h330',soft,2)
 if foot:h+=center(420,506,foot,25,muted)
 plate(name,h,title=title)
def summaryrows(name,title,rows):
 h=''
 n=len(rows)
 for i,(a,b) in enumerate(rows):
  y=94+i*int(426/n)
  hei=int(426/n)-9
  c=gold if i==0 else aqua
  h+=rect(26,y,788,hei,panel,14)
  h+=block(26,y,234,hei,a.split('|'),c,ink,25)
  lines=b.split('|')
  for j,z in enumerate(lines):h+=text(284,y+hei/2+8+(j-(len(lines)-1)/2)*29,z,25,white,500)
 plate(name,h,title=title)
def steps(name,title,raw):
 sequence(name,title,[line.split('|') for line in raw.split(';')])
def comparetext(name,title,a,b,end=None):
 compare(name,title,[(x.split(';')[0],x.split(';')[1:]) for x in (a,b)],end)
def timeline(name,title,raw):
 summaryrows(name,title,[x.split('=',1) for x in raw.split(';')])


bone='#f7e3be'
rim='#ba9063'
marrow='#ae7850'
violet='#d0aff6'
pink='#ee9db8'
slate='#405c6a'
def badge(x,y,i,c=aqua):return circle(x,y,18,c,ink,2)+center(x,y+8,str(i),24,ink)
def notes(h,rows,x=479,dy=133,start=132):
 for i,(a,b) in enumerate(rows):
  y=start+i*dy
  h+=badge(x,y-9,i+1)+text(x+28,y,a,25,gold)
  for j,l in enumerate(b.split('|')):h+=text(x-12,y+38+j*30,l,25,white,500)
 return h
def colx(i,n=2):
 return round(24+796/n*i)
def framed(h,x,y=0,scale=1,angle=0):return f'<g transform="translate({x} {y}) scale({scale}) rotate({angle})">'+h+'</g>'
def cortex(x,y,w,h,top=True,fill=bone,back=marrow):
 shape=rect(x,y,w,h,fill,4,rim,3)
 shape+=rect(x+w*.27,y+1,w*.46,h-2,back,2)
 for u in [x+w*.13,x+w*.87]:shape+=path(f'M{u} {y+9}v{h-18}',rim,2)
 return shape
def shaft(x,mid,wd,ht,gap=12,dx=0):
 a=cortex(x-wd/2,mid-ht-gap/2,wd,ht)
 a+=cortex(x-wd/2+dx,mid+gap/2,wd,ht)
 return a
def callus(x,y,w,h,c=bone,seam=False,rings=False):
 shoulder=w*.82
 a=path(f'M{-w*.62} {-h} C{-shoulder} {-h*.6} {-w} {-h*.49} {-w} 0 C{-w} {h*.54} {-shoulder} {h*.61} {-w*.62} {h} H{w*.62} C{shoulder} {h*.61} {w} {h*.53} {w} 0 C{w} {-h*.49} {shoulder} {-h*.6} {w*.62} {-h}Z',c,3,c)
 if rings:
  for j in [-1,1]:
   for i in range(5):
    a+=path(f'M{j*w*.55} {(i-2)*h*.32}l{j*w*.27} {-h*.25}',rim,3)
 if seam:a+=path(f'M{-w} -2L{-w*.3} 0L{w*.18} -3L{w} 2',ink,7)
 return framed(a,x,y)
def fixplate(x,y,h,pts=4):
 a=rect(x,y,36,h,'#86a3b2',10,'#d7ecf6',3)
 for i in range(pts):
  yy=y+22+(h-44)*i/(pts-1)
  a+=circle(x+18,yy,12,soft,'#d7ecf6',2)+path(f'M{x+12} {yy}h12M{x+18} {yy-6}v12',muted,2)
 return a


def hand(x=0,y=0,sc=1,dorsum=False):
 skin2='#d79a74'
 h=path('M104 346Q104 304 78 279L21 198Q8 174 20 165Q33 154 55 175L83 204L69 68Q69 43 87 43Q103 43 106 63L119 161L119 37Q119 16 138 16Q157 16 157 40L158 160L170 50Q171 28 190 31Q206 34 205 57L194 169L214 92Q220 72 237 78Q251 84 246 104L222 216Q211 273 196 308L192 346Z',shade,4,skin)
 if dorsum:
  for xx,yy,angle in [(137,37,0),(86,61,-5),(188,53,6),(228,99,16),(29,184,-35)]:
   h+=framed(rect(-10,-11,20,24,'#fae1cd',7,shade,2),xx,yy,1,angle)
  for i in range(4):h+=path(f'M{115+i*18} 305L{102+i*34} {188+(i-1)**2*5}',shade,2)
 else:
  h+=path('M85 208Q127 209 142 293M91 181Q142 209 199 185M119 233L207 202M106 313Q148 304 190 318M67 206L52 218',shade,3)
  for xx,yy in [(92,108),(137,88),(184,101),(221,136)]:
   h+=path(f'M{xx-10} {yy}h20 M{xx-8} {yy+32}h17',shade,2)
 return f'<g transform="translate({x} {y}) scale({sc})">'+(f'<g transform="translate(260) scale(-1 1)">{h}</g>' if dorsum else h)+'</g>'


def ankleView(lateral=True):
 a=path('M110 2L225 2L213 152Q220 212 322 243L402 264Q430 271 427 288Q429 309 399 310L228 296Q161 290 102 316Q49 318 46 280Q44 251 67 220Q102 185 110 2Z','#a88b72',3,'#4c5555')
 a+=path('M135 2L221 2L205 135Q214 151 230 173L229 188L117 179Q129 149 135 116Z',rim,3,bone)
 a+=path('M113 213L138 188Q174 183 213 193L269 227L250 255L212 246L141 241Z',rim,4,bone)
 a+=path('M63 274Q64 227 100 224L195 247L229 248L229 276Q153 274 107 300Q63 302 63 274Z',rim,3,bone)
 a+=path('M270 227L300 241L285 260L254 249Z',rim,3,bone)
 a+=path('M230 251L262 257L275 276L231 276Z',rim,3,bone)
 a+=path('M300 243L320 253L316 276L283 273Z',rim,3,bone)
 a+=path('M322 254L374 271L380 287L320 276Z M386 275L414 282V293L383 288Z',rim,3,bone)
 if lateral:a+=path('M123 2L165 2L163 121L177 175Q187 205 150 229Q117 213 116 181L135 115Z',rim,3,bone)
 return a
def pelvisView():
 a=path('M-79 -86Q0 -112 79 -86L36 12L0 63L-36 12Z',rim,3,bone)
 for i in (-1,1):
  a+=f'<g transform="scale({i} 1)">'
  a+=path('M74 -88C165 -213 279 -122 277 -73Q301 -45 258 7L214 50Q189 67 171 97L163 137Q143 187 100 176L16 135L10 105L107 63Q155 7 86 -11L55 -17Z',rim,4,bone)
  a+=path('M125 84Q168 93 136 143Q101 171 54 120Q70 100 125 84Z',rim,3,panel)
  a+=path('M95 -84Q172 -166 235 -84Q171 -98 129 -5L114 -27Z',shade,3,'#eabe8b')
  a+=circle(176,54,36,marrow,rim,3)+circle(177,53,24,'#916548')
  for j in range(3):a+=circle(21,-53+j*29,7,marrow)
  a+=path('M74 -83L55 -20',aqua,10)+'</g>'
 a+=rect(-10,105,20,31,aqua,3)
 return a
def hipneck():
 a=path('M274 393L279 250Q275 232 247 209L154 150 C104 206 27 163 25 100 C20 18 148 -5 169 86L268 138Q287 110 316 111Q353 122 330 173L328 216L329 393Z',rim,5,bone)
 a+=path('M304 387L301 238Q310 204 277 184L149 118',marrow,28)
 a+=path('M228 249L270 241L271 212Q246 218 228 249Z',rim,3,bone)
 return a

