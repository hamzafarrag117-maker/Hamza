#PART1
import pygame,math,random,array
pygame.init()
W,H=640,360
real=pygame.display.set_mode(
(0,0),pygame.FULLSCREEN)
SW,SH=real.get_size()
sc=pygame.Surface((W,H))
clk=pygame.time.Clock()
F=pygame.font.SysFont(None,26)
B=pygame.font.SysFont(None,44)
S=pygame.font.SysFont(None,17)
def txy(x,y):
 if SW<SH:
  return W-y/SH*W,x/SW*H
 return x/SW*W,y/SH*H
def snd(f,d):
 b=array.array('h')
 for i in range(int(22050*d)):
  x=int(12000*math.sin(6.28*f*i/22050))
  b.append(x);b.append(x)
 return pygame.mixer.Sound(buffer=b)
pygame.mixer.init(22050,-16,2)
kick=snd(90,.15);wh=snd(2200,.4)
goal=snd(660,.6);save=snd(300,.25)
notes=[snd(f,.35) for f in (392,523,659,784)]
def anthem():
 for n in notes:n.play()
TEAMS=[("Barcelona",(165,0,55),"FCB"),
("Real Madrid",(240,240,240),"RMA"),
("Atletico",(200,40,40),"ATM"),
("Sevilla",(220,220,220),"SEV"),
("Valencia",(240,140,0),"VAL"),
("Liverpool",(200,20,40),"LIV"),
("Man City",(110,190,235),"MCI"),
("Man United",(210,0,0),"MUN"),
("Arsenal",(220,30,30),"ARS"),
("Chelsea",(20,60,200),"CHE"),
("Tottenham",(230,230,230),"TOT"),
("Newcastle",(60,60,60),"NEW"),
("Bayern",(200,0,40),"BAY"),
("Dortmund",(240,200,0),"BVB"),
("Leverkusen",(200,0,30),"B04"),
("Leipzig",(220,220,220),"RBL"),
("Benfica",(220,0,0),"BEN"),
("Porto",(30,80,220),"POR"),
("Sporting",(0,150,70),"SCP"),
("Galatasaray",(220,80,0),"GAL"),
("Fenerbahce",(240,210,0),"FEN"),
("Besiktas",(40,40,40),"BES"),
("PSG",(0,40,120),"PSG"),
("Inter",(20,80,220),"INT"),
("Al Ahly",(200,0,0),"AHL"),
("Zamalek",(245,245,245),"ZAM"),
("Pyramids",(40,100,220),"PYR"),
("Ismaily",(240,200,0),"ISM"),
("Al Masry",(0,160,80),"MAS"),
("Smouha",(60,140,220),"SMO"),
("Egypt",(200,30,30),"EGY"),
("Morocco",(200,0,40),"MAR"),
("Argentina",(110,190,235),"ARG"),
("France",(30,60,200),"FRA"),
("England",(240,240,240),"ENG"),
("Spain",(220,30,30),"ESP"),
("Germany",(230,230,230),"GER"),
("Brazil",(240,210,0),"BRA"),
("Portugal",(180,0,40),"POR"),
("Netherlands",(240,120,0),"NED"),
("Italy",(40,90,220),"ITA"),
("USA",(40,60,180),"USA"),
("Mexico",(0,150,70),"MEX"),
("Japan",(40,60,200),"JPN"),
("Senegal",(0,170,80),"SEN"),
("Croatia",(220,220,220),"CRO")]
STARS=[("Yamal",89),("Mbappe",91),("Alvarez",88),
("Lukebakio",82),("Pepelu",81),("Salah",89),
("Haaland",91),("Fernandes",87),("Saka",88),
("Palmer",87),("Son",87),("Isak",88),
("Kane",90),("Guirassy",86),("Wirtz",88),
("Sesko",83),("Di Maria",84),("Samu",82),
("Gyokeres",87),("Osimhen",88),("Dzeko",82),
("Immobile",82),("Dembele",89),("Lautaro",89),
("Ashour",80),("Zizo",80),("Mayele",79),
("Fathy",77),("Salah Mohsen",77),("Hossam",76),
("Salah",89),("Hakimi",89),("Messi",90),
("Mbappe",91),("Bellingham",90),("Yamal",89),
("Musiala",88),("Vinicius",89),("Ronaldo",86),
("Van Dijk",89),("Barella",87),("Pulisic",85),
("Lozano",80),("Kubo",83),("Mane",85),
("Modric",86)]
state="menu";my=0;cpu=1;score=[0,0]
mode="match";pts=[0]*46;league_i=0
mtime=120;level=1;page=0
wc_stage=0;intro_t=0;form=0;pcd=0
celeb_t=0;celeb_team=0;comm="AHLAN BIKOM!"
FORMS=[[(6,36,'GK'),(28,16,'DF'),(28,56,'DF'),(45,36,'MF'),(58,14,'MF'),(58,58,'MF'),(57,36,'ST')],
[(6,36,'GK'),(25,14,'DF'),(25,36,'DF'),(25,58,'DF'),(48,22,'MF'),(48,50,'MF'),(60,36,'ST')],
[(6,36,'GK'),(30,20,'DF'),(30,52,'DF'),(45,14,'MF'),(45,58,'MF'),(55,28,'ST'),(55,44,'ST')]]
FORMN=["4-3-3","5-2-1","3-4-2"]
car_age=17;car_rate=65;car_goals=0
car_season=1;car_msg="You are 17. A scout found you!"
pen_kick=0;pen_score=0
pen_msg="TAP LEFT / CENTER / RIGHT";gk_dive=1
msg="";mt=0;roll=0;power=0
charging=sprint=pressure=False
throw=0;thrower=None;shot=0
last=0;cd=0;pt=0;gt=0;tl=120
FW,FH=120,72;ball=[60,36,0,0]
joy=[0,0];sid=None;bid=None;spos=[82,292]
stick=(82,292);players=[]
owner=None;me=None
def proj(x,y):
 t=y/FH
 return (0+W*x/FW,30+t*326,.5+t*.75)
def bg_make():
 bg=pygame.Surface((W,H))
 bg.fill((32,150,58))
 pygame.draw.rect(bg,(20,20,20),(0,0,W,30))
 for i in range(0,FW,12):
  if (i//12)%2:
   p=[proj(i,0)[:2],proj(i+12,0)[:2],
   proj(i+12,FH)[:2],proj(i,FH)[:2]]
   pygame.draw.polygon(bg,(42,172,68),p)
 pygame.draw.line(bg,(255,255,255),
 proj(60,0)[:2],proj(60,FH)[:2],3)
 cx,cy,k=proj(60,36)
 pygame.draw.circle(bg,(255,255,255),
 (int(cx),int(cy)),48,3)
 pygame.draw.rect(bg,(255,255,255),
 (proj(0,18)[0],proj(0,18)[1],
 proj(18,54)[0]-proj(0,18)[0],
 proj(18,54)[1]-proj(0,18)[1]),3)
 pygame.draw.rect(bg,(255,255,255),
 (proj(102,18)[0],proj(102,18)[1],
 proj(120,54)[0]-proj(102,18)[0],
 proj(120,54)[1]-proj(102,18)[1]),3)
 for gx in (0,FW):
  x1,y1,_=proj(gx,25);x2,y2,_=proj(gx,47)
  d=-14 if gx==0 else 14
  for i in range(6):
   yy=y1+(y2-y1)*i/5
   pygame.draw.line(bg,(220,220,220),(x1,yy),(x1+d,yy-6),1)
  pygame.draw.line(bg,(255,255,255),(x1,y1),(x1,y2),6)
  pygame.draw.line(bg,(255,255,255),(x1,y1),(x1+d,y1-8),4)
  pygame.draw.line(bg,(255,255,255),(x1+d,y1-8),(x1+d,y2-8),3)
 return bg
bg=bg_make()
def logo(x,y,i):
 c=TEAMS[i][1]
 pygame.draw.polygon(sc,c,[(x-16,y-18),
 (x+16,y-18),(x+16,y+6),(x,y+20),(x-16,y+6)])
 pygame.draw.polygon(sc,(255,255,255),
 [(x-16,y-18),(x+16,y-18),(x+16,y+6),
 (x,y+20),(x-16,y+6)],2)
 pygame.draw.rect(sc,(255,255,255),(x-16,y-6,32,6))
 if i%3==0:
  pygame.draw.circle(sc,(255,220,0),(x,y-11),6)
  pygame.draw.circle(sc,c,(x+3,y-12),5)
 elif i%3==1:
  pygame.draw.line(sc,(255,255,255),(x,y-17),(x,y-4),3)
  pygame.draw.line(sc,(255,255,255),(x-6,y-11),(x+6,y-11),3)
 else:
  pygame.draw.circle(sc,(255,220,0),(x,y-11),5)
 t=S.render(TEAMS[i][2],True,(255,255,255))
 sc.blit(t,(x-t.get_width()//2,y+2))
class P:
 def __init__(s,x,y,t,r):
  s.x,s.y,s.t,s.r=x,y,t,r
  s.hx,s.hy,s.a=x,y,random.random()*6
  s.fall=0
  s.skin=random.choice([(245,195,150),
  (210,150,105),(160,105,70),(115,75,50)])
  s.beard=random.random()<.4
 def move(s,tx,ty,sp):
  dx,dy=tx-s.x,ty-s.y
  d=math.hypot(dx,dy)
  if d>.3:
   s.x+=dx/d*sp;s.y+=dy/d*sp;s.a+=.5
 def draw(s):
  x,y,k=proj(s.x,s.y)
  c=TEAMS[my if s.t==0 else cpu][1]
  if s.r=='GK':c=(240,200,0)
  if s.fall>0:
   pygame.draw.ellipse(sc,c,(x-34*k,y-16*k,58*k,20*k))
   pygame.draw.circle(sc,s.skin,(int(x+32*k),int(y-10*k)),max(3,int(9*k)))
   pygame.draw.line(sc,s.skin,(x-30*k,y-6*k),(x-48*k,y),5)
   return
  r=math.sin(s.a)*6*k
  pygame.draw.ellipse(sc,(0,55,0),
  (x-14*k,y-3*k,28*k,9*k))
  pygame.draw.line(sc,s.skin,
  (x-5*k,y-14*k),(x-6*k+r,y-2*k),5)
  pygame.draw.line(sc,s.skin,
  (x+5*k,y-14*k),(x+6*k-r,y-2*k),5)
  pygame.draw.ellipse(sc,(255,80,0),
  (x-11*k+r,y-4*k,11*k,5*k))
  pygame.draw.ellipse(sc,(255,80,0),
  (x+1*k-r,y-4*k,11*k,5*k))
  pygame.draw.rect(sc,(25,25,25),
  (x-10*k,y-24*k,20*k,12*k))
  if s==thrower and throw>0:
   pygame.draw.line(sc,s.skin,
   (x,y-40*k),(x-12*k,y-78*k),4)
   pygame.draw.line(sc,s.skin,
   (x,y-40*k),(x+12*k,y-78*k),4)
  else:
   pygame.draw.line(sc,s.skin,
   (x-10*k,y-42*k),(x-15*k,y-24*k),4)
   pygame.draw.line(sc,s.skin,
   (x+10*k,y-42*k),(x+15*k,y-24*k),4)
  pygame.draw.rect(sc,c,
  (x-11*k,y-48*k,22*k,26*k),border_radius=5)
  pygame.draw.circle(sc,s.skin,
  (int(x),int(y-58*k)),max(3,int(9*k)))
  salah=(not s.t and s.r=='ST'
  and TEAMS[my][0] in ("Liverpool","Egypt"))
  if salah:
   for dx,dy in [(-7,-64),(-3,-67),(2,-67),
   (7,-64),(-8,-60),(8,-60)]:
    pygame.draw.circle(sc,(25,20,18),
    (int(x+dx*k),int(y+dy*k)),max(2,int(4*k)))
   pygame.draw.arc(sc,(25,20,18),
   (x-8*k,y-62*k,16*k,14*k),.3,2.8,4)
  else:
   pygame.draw.arc(sc,(35,25,20),
   (x-9*k,y-68*k,18*k,14*k),0,3.2,5)
   if s.beard:
    pygame.draw.arc(sc,(35,25,20),
    (x-8*k,y-62*k,16*k,14*k),.3,2.8,3)
  if s==me:
   pygame.draw.polygon(sc,(255,255,0),
   [(x,y-76*k),(x-7*k,y-89*k),(x+7*k,y-89*k)])
   #PART2
def reset(team=0):
 global players,ball,owner,me,msg,mt,comm
 global shot,throw,thrower
 players=[];pos=FORMS[form]
 for x,y,r in pos:players.append(P(x,y,0,r))
 for x,y,r in pos:players.append(P(FW-x,y,1,r))
 ball=[60.,36.,0,0];shot=throw=0
 thrower=None;me=players[6]
 owner=players[6 if team==0 else 13]
 owner.x=59 if team==0 else 61
 owner.y=36;msg="KICK OFF!";mt=60;wh.play()
 comm=STARS[my][0].upper()+" YABDAA EL HOGOOM!"
def btns():
 if owner and owner.t==0:
  return {'SHOOT':((548,238),30,(220,40,40)),
  'THROUGH':((472,282),28,(240,190,0)),
  'PASS':((548,320),30,(30,180,80)),
  'DASH':((612,282),26,(240,140,0))}
 return {'SLIDE':((548,238),30,(200,40,40)),
 'SWITCH':((472,282),28,(40,120,240)),
 'PRESSURE':((548,320),30,(160,60,200)),
 'DASH':((612,282),26,(240,140,0))}
def aimed():
 if math.hypot(joy[0],joy[1])<.25:return None
 best=None;bs=.55
 for p in players:
  if p.t or p==owner or p.r=='GK':continue
  dx,dy=p.x-owner.x,p.y-owner.y
  d=math.hypot(dx,dy)
  if 3<d<58:
   al=dx/d*joy[0]+dy/d*joy[1]
   if al>bs:best,bs=p,al
 return best
def act(n,down=True):
 global owner,me,msg,mt,last,cd,pcd,comm
 global charging,power,sprint,pressure
 if n=='DASH':sprint=down;return
 if n=='PRESSURE':pressure=down;return
 if not down or throw>0:return
 if n=='SHOOT':charging=True;power=0;return
 if n=='SWITCH':
  m=[p for p in players if not p.t and p.r!='GK']
  me=min(m,key=lambda p:math.hypot(
  p.x-ball[0],p.y-ball[1]));return
 if n=='SLIDE':
  if cd>0:return
  cd=55;me.fall=32;me.move(ball[0],ball[1],7)
  comm="ZAHLAKA! WAQA3 WA QAM!"
  if owner and owner.t==1:
   if math.hypot(me.x-owner.x,me.y-owner.y)<5.5:
    if random.random()<.7:
     owner=me;msg="TACKLE!";mt=50
    else:
     msg="FOUL!";mt=80;wh.play();owner=players[10]
  return
 if not owner or owner.t:return
 kick.play();last=0;pcd=16
 if n=='PASS':
  if owner.x>108 and (owner.y<12 or owner.y>60):
   ball[2]=(106-owner.x)*.07
   ball[3]=(36-owner.y)*.07
   owner=None;me=players[6]
   me.x,me.y=103,36;msg="CROSS!";mt=55
   comm="ARDIYA KHATIRA!";return
  t=aimed()
  if t:
   ball[2]=(t.x-owner.x)*.09
   ball[3]=(t.y-owner.y)*.09
   owner=None;me=t;comm="TAMRIRA HELWA!"
  else:
   ball[2]=joy[0]*2 or 2;ball[3]=joy[1]*2
   owner=None;msg="BAD PASS!";mt=50
 if n=='THROUGH':
  t=aimed() or max([p for p in players
  if not p.t and p!=owner],key=lambda p:p.x)
  ball[2]=(t.x+12-owner.x)*.06
  ball[3]=(t.y-owner.y)*.06
  owner=None;me=t;msg="THROUGH!";mt=45
  comm="BAYNIYA! ENFERAD!"
def button(x,y,w,h,txt,col):
 pygame.draw.rect(sc,col,(x,y,w,h),border_radius=10)
 t=F.render(txt,True,(255,255,255))
 sc.blit(t,(x+w//2-t.get_width()//2,y+8))
 return pygame.Rect(x,y,w,h)
def center(txt,y,f,col=(255,255,255)):
 t=f.render(txt,True,col)
 sc.blit(t,(W//2-t.get_width()//2,y))
 #PART3
run=True
while run:
 click=None;dt=clk.tick(60)/1000
 if state=="match":tl-=dt;pcd=max(0,pcd-1)
 if charging:power=min(100,power+2.2)
 for e in pygame.event.get():
  if e.type==pygame.QUIT:run=False
  if e.type in (pygame.FINGERDOWN,
  pygame.MOUSEBUTTONDOWN):
   fid=getattr(e,'finger_id',999)
   if e.type==pygame.FINGERDOWN:
    x,y=txy(e.x*SW,e.y*SH)
   else:x,y=txy(e.pos[0],e.pos[1])
   click=(x,y)
   if state=="match":
    if sid is None and math.hypot(x-82,y-292)<68:
     sid=fid;spos=[x,y];click=None
    else:
     for n,v in btns().items():
      c,r,col=v
      if math.hypot(x-c[0],y-c[1])<r:
       bid=fid;act(n,True);click=None
  if e.type in (pygame.FINGERMOTION,
  pygame.MOUSEMOTION):
   fid=getattr(e,'finger_id',999)
   if sid is not None and fid==sid:
    if e.type==pygame.FINGERMOTION:
     x,y=txy(e.x*SW,e.y*SH)
    else:x,y=txy(e.pos[0],e.pos[1])
    dx,dy=x-82,y-292;d=math.hypot(dx,dy)
    if d>40:dx,dy=dx/d*40,dy/d*40
    spos=[82+dx,292+dy];joy=[dx/40,dy/40]
  if e.type in (pygame.FINGERUP,
  pygame.MOUSEBUTTONUP):
   fid=getattr(e,'finger_id',999)
   if fid==sid:
    sid=None;spos=[82,292];joy=[0,0]
   if fid==bid:
    bid=None
    if charging and owner and not owner.t:
     kick.play();last=0;pcd=15
     ball[2]=1.4+power*.035
     ball[3]=(36-owner.y)*.05+joy[1]*.6
     comm=STARS[my][0].upper()+" YSADDID!"
     if power>88:
      ball[3]+=random.choice([-1,1])*1.6
      msg="TOO MUCH POWER!";mt=60
     owner=None;shot=45
    charging=sprint=pressure=False
 if state=="menu":
  sc.blit(bg,(0,0))
  pygame.draw.rect(sc,(0,0,0),
  (140,5,360,350),border_radius=16)
  center("HAMZA FOOTBALL",22,B,(255,220,0))
  r1=button(200,62,240,34,"ENTER MATCH",(30,160,70))
  r2=button(200,102,240,34,"PENALTIES",(240,140,0))
  r3=button(200,142,240,34,"LEAGUE",(40,120,240))
  r7=button(200,182,240,34,"CAREER",(200,60,160))
  r8=button(200,222,240,34,"WORLD CUP 2026",(220,180,0))
  r4=button(200,262,115,34,"EXIT",(200,40,40))
  r9=button(325,262,115,34,"FORMATION",(0,150,150))
  lv=["EASY","NORMAL","HARD"][level]
  r5=button(155,304,160,34,"TIME "+str(mtime//60)+" MIN",(90,90,90))
  r6=button(325,304,160,34,lv,(150,60,180))
  if click:
   if r1.collidepoint(click):mode="match";page=0;state="teams"
   if r2.collidepoint(click):mode="pen";page=0;state="teams"
   if r3.collidepoint(click):
    mode="league";pts=[0]*46;league_i=0;page=0;state="teams"
   if r7.collidepoint(click):
    mode="career";car_age=17;car_rate=65
    car_goals=0;car_season=1;page=0
    car_msg="You are 17. A scout found you!";state="teams"
   if r8.collidepoint(click):
    mode="wc";wc_stage=0;intro_t=0;page=2;state="intro"
   if r4.collidepoint(click):run=False
   if r9.collidepoint(click):state="form"
   if r5.collidepoint(click):
    times=[60,120,180,300,600]
    mtime=times[(times.index(mtime)+1)%5]
   if r6.collidepoint(click):level=(level+1)%3
 elif state=="form":
  sc.blit(bg,(0,0));center("FORMATION "+FORMN[form],24,B,(255,220,0))
  for x,y,r in FORMS[form]:
   px,py,k=proj(x,y)
   pygame.draw.circle(sc,(220,40,40),(int(px),int(py)),17)
   t=S.render(r,True,(255,255,255));sc.blit(t,(px-9,py-7))
  rs=[]
  for n in range(3):
   col=(30,180,70) if n==form else (90,90,90)
   rs.append(button(120+n*145,300,130,40,FORMN[n],col))
  rb=button(520,20,100,38,"BACK",(200,40,40))
  if click:
   for n in range(3):
    if rs[n].collidepoint(click):form=n
   if rb.collidepoint(click):state="menu"
 elif state=="teams":
  sc.blit(bg,(0,0));center("CHOOSE YOUR CLUB",22,B)
  for n in range(12):
   i=page*12+n
   if i>=len(TEAMS):break
   x=20+(n%3)*205;y=52+(n//3)*66
   col=TEAMS[i][1]
   if col[0]>230 and col[1]>230:col=(145,145,145)
   r=button(x,y,195,54,"    "+TEAMS[i][0],col)
   logo(x+24,y+27,i)
   if click and r.collidepoint(click):
    my=i;cpu=(i+1)%len(TEAMS);score=[0,0];tl=mtime
    if mode=="pen":
     pen_kick=0;pen_score=0;gk_dive=1
     pen_msg="TAP LEFT / CENTER / RIGHT";state="pen"
    elif mode=="wc":
     cpu=random.choice([j for j in range(30,46) if j!=my])
     state="squad"
    else:state="squad"
  rn=button(245,320,150,36,"NEXT >",(40,120,240))
  if click and rn.collidepoint(click):page=(page+1)%4
 elif state=="squad":
  sc.blit(bg,(0,0))
  pygame.draw.rect(sc,(0,0,0),(110,20,420,320),border_radius=16)
  logo(180,70,my);logo(460,70,cpu)
  center(TEAMS[my][0],42,B,(255,220,0))
  center("STAR: "+STARS[my][0],105,B)
  center("RATING "+str(STARS[my][1]),150,B,(255,230,0))
  center("VS "+TEAMS[cpu][0]+" - "+STARS[cpu][0]+" "+str(STARS[cpu][1]),200,F)
  center("FORMATION "+FORMN[form],232,F)
  r1=button(170,275,140,46,"PLAY",(30,160,70))
  r2=button(340,275,140,46,"BACK",(200,40,40))
  if click:
   if r2.collidepoint(click):state="teams"
   if r1.collidepoint(click):
    anthem()
    if mode=="career":state="career"
    elif mode=="wc":state="wc"
    else:reset();state="match"
 elif state=="celeb":
  celeb_t+=1;sc.blit(bg,(0,0))
  z=1+celeb_t/45
  c=TEAMS[my if celeb_team==0 else cpu][1]
  skin=(190,130,90)
  pygame.draw.rect(sc,c,(320-45*z,190-40*z,90*z,110*z),border_radius=16)
  pygame.draw.line(sc,skin,(320-45*z,210),(320-95*z,150),int(14*z))
  pygame.draw.line(sc,skin,(320+45*z,210),(320+95*z,150),int(14*z))
  pygame.draw.circle(sc,skin,(320,int(150-35*z)),int(38*z))
  for dx,dy in [(-30,-18),(-15,-32),(5,-35),(25,-28),(35,-12)]:
   pygame.draw.circle(sc,(25,20,18),(int(320+dx*z),int(150-35*z+dy*z)),int(15*z))
  center("GOOOAL!",35,B,(255,220,0))
  nm=STARS[my][0] if celeb_team==0 else STARS[cpu][0]
  center(nm.upper()+"!",300,B)
  if celeb_t>150 or click:
   reset(1 if celeb_team==0 else 0);state="match"
 elif state=="career":
  sc.blit(bg,(0,0))
  pygame.draw.rect(sc,(0,0,0),(90,25,460,310),border_radius=16)
  logo(150,75,my);center("PLAYER CAREER",42,B,(255,220,0))
  center(TEAMS[my][0]+"  AGE "+str(car_age),92,F)
  center("RATING "+str(car_rate)+"  GOALS "+str(car_goals),122,F)
  center("SEASON "+str(car_season),152,F)
  center(car_msg,190,S,(255,230,0))
  r1=button(130,225,170,44,"PLAY MATCH",(30,160,70))
  r2=button(340,225,170,44,"TRAIN",(240,140,0))
  r3=button(235,282,170,40,"MENU",(200,40,40))
  if click:
   if r3.collidepoint(click):state="menu"
   if r2.collidepoint(click):
    car_rate=min(99,car_rate+1)
    car_msg=random.choice(["Great training! Coach is happy.",
    "You trained shooting all day!","Fans chant your name!"])
   if r1.collidepoint(click):
    cpu=random.choice([i for i in range(len(TEAMS)) if i!=my])
    score=[0,0];tl=mtime;anthem();reset();state="match"
 elif state=="pen":
  sc.blit(bg,(0,0))
  pygame.draw.rect(sc,(255,255,255),(120,55,400,150),6)
  for i in range(1,6):
   pygame.draw.line(sc,(200,200,200),(120+i*66,55),(120+i*66,205),1)
  gx=[190,320,450][gk_dive];skin=(210,150,105)
  pygame.draw.line(sc,skin,(gx-18,125),(gx-48,100),9)
  pygame.draw.line(sc,skin,(gx+18,125),(gx+48,100),9)
  pygame.draw.circle(sc,(255,255,255),(gx-52,98),10)
  pygame.draw.circle(sc,(255,255,255),(gx+52,98),10)
  pygame.draw.rect(sc,(240,200,0),(gx-24,112,48,58),border_radius=8)
  pygame.draw.line(sc,skin,(gx-12,170),(gx-18,205),10)
  pygame.draw.line(sc,skin,(gx+12,170),(gx+18,205),10)
  pygame.draw.circle(sc,skin,(gx,88),20)
  pygame.draw.arc(sc,(35,25,20),(gx-20,66,40,28),0,3.2,10)
  pygame.draw.circle(sc,(20,20,20),(gx-7,88),3)
  pygame.draw.circle(sc,(20,20,20),(gx+7,88),3)
  c=TEAMS[my][1]
  pygame.draw.line(sc,skin,(292,252),(268,282),10)
  pygame.draw.line(sc,skin,(348,252),(372,282),10)
  pygame.draw.rect(sc,c,(288,238,64,52),border_radius=10)
  center(TEAMS[my][2],252,F)
  pygame.draw.rect(sc,(20,20,20),(292,290,56,24))
  pygame.draw.line(sc,skin,(306,314),(300,345),12)
  pygame.draw.line(sc,skin,(334,314),(352,338),12)
  pygame.draw.ellipse(sc,(255,80,0),(288,340,24,10))
  pygame.draw.ellipse(sc,(255,80,0),(344,334,24,10))
  pygame.draw.circle(sc,skin,(320,218),22)
  if TEAMS[my][0] in ("Liverpool","Egypt"):
   for dx,dy in [(-16,-8),(-8,-16),(2,-17),(12,-13),(17,-4),(-18,2)]:
    pygame.draw.circle(sc,(25,20,18),(320+dx,218+dy),9)
  else:pygame.draw.circle(sc,(35,25,20),(320,210),22)
  pygame.draw.circle(sc,skin,(298,220),6)
  pygame.draw.circle(sc,skin,(342,220),6)
  pygame.draw.circle(sc,(255,255,255),(368,342),15)
  pygame.draw.circle(sc,(30,30,30),(368,342),5)
  center("PENALTIES "+TEAMS[my][2],22,B,(255,220,0))
  center("GOALS "+str(pen_score)+" / "+str(pen_kick),212,F)
  if pen_kick>=5:center(pen_msg,322,F,(255,230,0))
  else:
   for i,txt in enumerate(["LEFT","CENTER","RIGHT"]):
    t=F.render(txt,True,(255,255,255))
    sc.blit(t,(85+i*213-t.get_width()//2,322))
  if click:
   if pen_kick>=5:state="menu"
   else:
    zone=0 if click[0]<213 else 1 if click[0]<427 else 2
    gk_dive=random.randint(0,2);pen_kick+=1;kick.play()
    if zone!=gk_dive:
     pen_score+=1;pen_msg="GOAL!";goal.play()
    else:pen_msg="SAVED!";save.play()
    if pen_kick>=5:
     pen_msg="FULL TIME "+str(pen_score)+"/5 - TAP TO EXIT"
 elif state=="intro":
  intro_t+=1;sc.fill((10,10,40))
  bx=120+(intro_t*4)%400
  if intro_t<110:
   for i in range(7):
    pygame.draw.rect(sc,(200,30,50) if i%2==0 else (255,255,255),(120,70+i*26,400,26))
   pygame.draw.rect(sc,(30,50,150),(120,70,170,104))
   for i in range(30):
    pygame.draw.circle(sc,(255,255,255),(135+i%6*26,85+i//6*20),4)
   center("USA 2026",275,B,(255,220,0))
  elif intro_t<220:
   center("USA MEMORY 1994",40,B,(255,220,0))
   pygame.draw.rect(sc,(255,255,255),(420,110,150,110),6)
   pygame.draw.circle(sc,(255,255,255),(bx,190),18)
   center("THE WORLD CUP IN AMERICA!",260,F)
  elif intro_t<330:
   center("EGYPT MEMORY",40,B,(255,220,0))
   pygame.draw.rect(sc,(200,30,30),(120,80,400,60))
   pygame.draw.rect(sc,(255,255,255),(120,140,400,60))
   pygame.draw.rect(sc,(20,20,20),(120,200,400,60))
   pygame.draw.circle(sc,(255,255,255),(bx,285),16)
   center("SALAH LEADS EGYPT!",305,F)
  elif intro_t<440:
   center("ENGLAND MEMORY 1966",40,B,(255,220,0))
   pygame.draw.polygon(sc,(240,200,0),[(288,110),(352,110),(338,190),(302,190)])
   pygame.draw.rect(sc,(240,200,0),(313,190,14,40))
   pygame.draw.circle(sc,(255,255,255),(bx,285),16)
   center("FOOTBALL COMES HOME?",305,F)
  elif intro_t<550:
   center("REMEMBER?",45,B,(255,220,0))
   for n,yr in enumerate(["2014","2018","2022"]):
    x=170+n*150
    pygame.draw.polygon(sc,(240,200,0),[(x-32,110),(x+32,110),(x+18,175),(x-18,175)])
    pygame.draw.rect(sc,(240,200,0),(x-7,175,14,35))
    t=F.render(yr,True,(255,255,255));sc.blit(t,(x-22,235))
  else:
   pygame.draw.rect(sc,(200,20,40),(255,205,130,110),border_radius=16)
   center("SALAH",245,B)
   pygame.draw.circle(sc,(190,130,90),(320,150),52)
   for dx,dy in [(-42,-25),(-25,-45),(0,-52),(28,-45),(45,-22),(-50,0),(50,0)]:
    pygame.draw.circle(sc,(25,20,18),(320+dx,150+dy),20)
   pygame.draw.arc(sc,(25,20,18),(282,145,76,62),.3,2.8,10)
   center("2026 IS HERE!",35,B,(255,220,0))
  center("TAP TO SKIP",335,S)
  if click or intro_t>660:state="teams"
 elif state=="wc":
  sc.blit(bg,(0,0))
  pygame.draw.rect(sc,(0,0,0),(80,20,480,320),border_radius=16)
  center("WORLD CUP 2026",38,B,(255,220,0))
  stages=["GROUP","QUARTER FINAL","SEMI FINAL","FINAL","CHAMPION!"]
  for n,sname in enumerate(stages[:4]):
   col=(30,180,70) if n<wc_stage else (240,180,0) if n==wc_stage else (90,90,90)
   button(110+n*112,95,104,42,sname.split()[0],col)
  logo(220,190,my);logo(420,190,cpu)
  center("VS",172,B)
  center(TEAMS[my][0]+"  vs  "+TEAMS[cpu][0],228,F)
  center(stages[wc_stage],258,F,(255,230,0))
  r1=button(140,292,170,42,"PLAY",(30,160,70))
  r2=button(340,292,170,42,"MENU",(200,40,40))
  if click:
   if r2.collidepoint(click):state="menu"
   if r1.collidepoint(click) and wc_stage<4:
    score=[0,0];tl=mtime;anthem();reset();state="match"
 elif state=="league":
  sc.blit(bg,(0,0));center("LEAGUE TABLE",24,B,(255,220,0))
  order=sorted(range(len(TEAMS)),key=lambda i:-pts[i])
  for n,i in enumerate(order[:12]):
   txt=str(n+1)+". "+TEAMS[i][0]+"  "+str(pts[i])+" PTS"
   t=S.render(txt,True,(255,255,0) if i==my else (255,255,255))
   sc.blit(t,(200,58+n*18))
  center("YOUR POS "+str(order.index(my)+1)+" / 46",278,S,(255,230,0))
  r1=button(110,300,190,44,"NEXT MATCH",(30,160,70))
  r2=button(340,300,190,44,"MENU",(200,40,40))
  if click:
   if r2.collidepoint(click):state="menu"
   if r1.collidepoint(click):
    league_i+=1;cpu=(my+1+league_i)%len(TEAMS)
    if cpu==my:cpu=(cpu+1)%len(TEAMS)
    score=[0,0];tl=mtime;anthem();reset();state="match"
    #PART4
 elif state=="match":
  lv=[.75,1,1.3][level]
  cd=max(0,cd-1);pt-=1;shot=max(0,shot-1)
  if me.fall>0:me.fall-=1
  if tl<=0:
   wh.play()
   if mode=="league":
    if score[0]>score[1]:pts[my]+=3
    elif score[0]==score[1]:pts[my]+=1;pts[cpu]+=1
    else:pts[cpu]+=3
    state="league"
   elif mode=="career":
    car_goals+=score[0];car_age+=1
    if score[0]>score[1]:
     car_rate=min(99,car_rate+2)
     car_msg="WIN! Newspapers talk about you!"
    elif score[0]==score[1]:car_msg="Draw. Coach wants more."
    else:
     car_rate=max(50,car_rate-1)
     car_msg="Loss... train harder!"
    if car_age>35:car_msg="LEGEND! Career finished, tap MENU"
    state="career"
   elif mode=="wc":
    if score[0]>score[1] or (score[0]==score[1] and wc_stage==0):
     wc_stage+=1
     cpu=random.choice([i for i in range(30,46) if i!=my])
    else:wc_stage=0
    state="wc"
   else:state="menu"
  if throw>0:
   throw-=1;ball[0],ball[1]=thrower.x,thrower.y
   if throw==0:
    m=[p for p in players if p.t==thrower.t
    and p!=thrower and p.r!='GK']
    t=min(m,key=lambda p:math.hypot(
    p.x-thrower.x,p.y-thrower.y))
    ball[2]=(t.x-thrower.x)*.07
    ball[3]=(t.y-thrower.y)*.07
    last=thrower.t;owner=None;pcd=14
    if not t.t:me=t
    thrower=None
  sp=1.05 if sprint else .72
  if throw==0 and me.fall<=0:
   if pressure and owner and owner.t:
    me.move(owner.x,owner.y,.85)
   else:me.x+=joy[0]*sp;me.y+=joy[1]*sp*.8
  me.x=max(1,min(119,me.x));me.y=max(1,min(71,me.y))
  me.a+=abs(joy[0])
  if owner and owner.t and throw==0:
   if cd<=0 and math.hypot(me.x-owner.x,me.y-owner.y)<3.2:
    if random.random()<.08:owner=me;msg="STOLEN!";mt=45
  if owner and not owner.t and owner.r!='GK' and throw==0:
   ch=min([q for q in players if q.t and q.r!='GK'],key=lambda q:math.hypot(q.x-owner.x,q.y-owner.y))
   if math.hypot(ch.x-owner.x,ch.y-owner.y)<3.2 and random.random()<.04*lv:
    owner=ch;msg="BALL STOLEN!";mt=55;cd=90;pt=70
  if owner and owner.r=='GK':
   gt+=1
   if gt>55:
    gt=0;m=[p for p in players
    if p.t==owner.t and p.r!='GK']
    t=random.choice(m)
    ball[2]=(t.x-owner.x)*.06
    ball[3]=(t.y-owner.y)*.06
    owner=None;msg="GK ATTACK!";mt=55;pcd=14
  else:gt=0
  if owner and throw==0:
   ball[0]=owner.x+(1.7 if not owner.t else -1.7)
   ball[1]=owner.y+1
  elif not owner:
   ball[0]+=ball[2];ball[1]+=ball[3]
   roll+=math.hypot(ball[2],ball[3])*.5
   ball[2]*=.99;ball[3]*=.99
   gk=players[7] if ball[2]>0 else players[0]
   blk=[p for p in players if p.r!='GK'
   and math.hypot(p.x-ball[0],p.y-ball[1])<2]
   if shot and pcd<=0 and blk:
    msg="BLOCKED!";mt=60;shot=0;pcd=12
    comm="ETKHABATET FI EL MODAFE3!"
    ball[2]*=-.35;ball[3]+=random.choice([-.8,.8])
   elif shot and abs(ball[0]-gk.x)<3 and abs(ball[1]-gk.y)<8 and random.random()<.35:
    msg="SAVED!";mt=85;save.play();shot=0;owner=gk
    comm="EL HARES YONQEZHA!"
   elif ball[0]>=119 and 25<ball[1]<47:
    score[0]+=1;goal.play();wh.play()
    celeb_team=0;celeb_t=0;state="celeb"
    comm="GOOOAL! YA SALAAAM!"
   elif ball[0]<=1 and 25<ball[1]<47:
    score[1]+=1;goal.play();wh.play()
    celeb_team=1;celeb_t=0;state="celeb"
    comm="GOAL LEL KHASM!"
   elif ball[1]<0 or ball[1]>FH:
    msg="THROW-IN!";mt=90;wh.play()
    comm="RAMYET TAMAS!"
    side=2 if ball[1]<36 else FH-2
    thrower=players[13] if last==0 else me
    thrower.x=max(3,min(117,ball[0]));thrower.y=side
    owner=thrower;throw=80
    if not thrower.t:me=thrower
   elif ball[0]>FW:
    if last==1:
     msg="CORNER! PASS=CROSS";mt=90;wh.play()
     comm="ROKNYA! ARDIYA GAYA!"
     ball[0]=FW-3;ball[1]=3 if ball[1]<36 else FH-3
     ball[2]=ball[3]=0;owner=me;me.x,me.y=ball[0],ball[1]
    else:
     msg="GOAL KICK!";mt=80;wh.play()
     comm="DARBET MARMA LEL HARES!"
     owner=players[7];ball[2]=ball[3]=0
   elif ball[0]<0:
    if last==0:
     msg="CORNER FOR CPU!";mt=90;wh.play()
     ball[0]=3;ball[1]=3 if ball[1]<36 else FH-3
     ball[2]=ball[3]=0;owner=players[13]
     owner.x,owner.y=ball[0],ball[1]
    else:
     msg="GOAL KICK!";mt=80;wh.play()
     owner=players[0];ball[2]=ball[3]=0
  for p in players:
   if p==me or p==thrower:continue
   if owner==p and p.t:
    if pt<=0 and random.random()<.02*lv:
     m=[q for q in players if q.t and q!=p and q.r!='GK']
     owner=random.choice(m);pt=70
    else:p.move(0,36,.30*lv)
    if owner==p and p.x<28:
     ball[2]=-2.6;ball[3]=(36-p.y)*.06
     owner=None;shot=45;last=1;kick.play();pcd=15
   elif p.r=='GK':p.move(p.hx,max(24,min(48,ball[1])),.42*lv)
   elif p.t:
    ch=min([q for q in players if q.t and q.r!='GK'],key=lambda q:math.hypot(q.x-ball[0],q.y-ball[1]))
    if p==ch:p.move(ball[0],ball[1],.32*lv)
    else:
     m=players[players.index(p)-7]
     p.move((p.hx+m.x)/2+5,(p.hy+m.y)/2,.20)
   elif not p.t:p.move(p.hx+(ball[0]-60)*.35,p.hy+(ball[1]-36)*.15,.20)
   else:p.move(p.hx+(ball[0]-60)*.25,p.hy,.18)
   if not owner and not shot and throw==0 and pcd<=0:
    if math.hypot(p.x-ball[0],p.y-ball[1])<2.6:
     owner=p;last=p.t
     if not p.t and p.r!='GK':me=p
  if not owner and not shot and throw==0 and pcd<=0:
   if math.hypot(me.x-ball[0],me.y-ball[1])<2.6 and me.r!='GK':
    owner=me;last=0
  sc.blit(bg,(0,0))
  logo(28,18,my);logo(612,18,cpu)
  for p in sorted(players,key=lambda p:p.y):p.draw()
  bx,by,k=proj(max(0,min(120,ball[0])),max(0,min(72,ball[1])))
  cy=int(by-88*k) if throw>0 else int(by-7*k)
  pygame.draw.circle(sc,(255,255,255),(int(bx),cy),max(3,int(9*k)))
  pygame.draw.circle(sc,(30,30,30),(int(bx),cy),max(1,int(3*k)))
  pygame.draw.circle(sc,(90,90,90),stick,50,3)
  pygame.draw.circle(sc,(230,230,230),(int(spos[0]),int(spos[1])),25)
  for n,v in btns().items():
   c,r,col=v;pygame.draw.circle(sc,col,c,r)
   pygame.draw.circle(sc,(255,255,255),c,r,3)
   t=S.render(n,True,(255,255,255))
   sc.blit(t,(c[0]-t.get_width()//2,c[1]-7))
  if charging:
   pygame.draw.rect(sc,(255,255,255),(245,322,150,14),2)
   pygame.draw.rect(sc,(255,60,0) if power>88 else (60,220,60),(247,324,int(146*power/100),10))
  mm=int(max(0,tl))//60;ss=int(max(0,tl))%60
  center(TEAMS[my][2]+" "+str(score[0])+" - "+str(score[1])+" "+TEAMS[cpu][2]+"  "+str(mm)+":"+str(ss).zfill(2),5,F)
  center(comm,338,S,(255,255,150))
  if mt>0:mt-=1;center(msg,140,B,(255,230,0))
 if SW<SH:
  img=pygame.transform.scale(pygame.transform.rotate(sc,90),(SW,SH))
 else:img=pygame.transform.scale(sc,(SW,SH))
 real.blit(img,(0,0));pygame.display.flip()
pygame.quit()
