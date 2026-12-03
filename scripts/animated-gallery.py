import os, math
from PIL import Image, ImageDraw, ImageFont
items=[["palimpsesto","PALIMPSESTO"],["paradox","PARADOX"],["cosmos-lab","COSMOS LAB"],["cortex","CORTEX"],["orbit-eye","ORBIT EYE"],["theory-atlas","THEORY ATLAS"],["hegemony","HEGEMONY"],["pax","PAX"],["aoth","AOTH"],["efimeria-one","EFIMERIA ONE"],["axon","AXON"],["beta-star","BETA STAR MONITOR"]]
os.makedirs("assets/gallery",exist_ok=True)
font=lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n)
colors=["#70d6ff","#ffbd69","#a78bfa","#79e5b5"]
for idx,(slug,title) in enumerate(items):
 frames=[]
 c=colors[idx%len(colors)]
 for k in range(32):
  im=Image.new("RGB",(640,360),"#0d1424"); d=ImageDraw.Draw(im)
  for x in range(0,640,32): d.line((x,0,x,360),fill="#172238")
  for y in range(0,360,32): d.line((0,y,640,y),fill="#172238")
  d.rounded_rectangle((24,24,616,336),radius=18,outline=c,width=2)
  d.text((48,48),"PROJECT / "+str(idx+1).zfill(2),font=font(15),fill=c)
  d.text((48,88),title,font=font(29),fill="#f3f6ff")
  d.text((48,294),"CONCEPT VISUAL  /  MARIOS DINAKUS",font=font(13),fill="#95a7be")
  for j in range(5):
   pts=[(55+i*5,220+int(30*math.sin(i/15+k*math.pi/16+j*.8))+j*7) for i in range(106)]
   d.line(pts,fill=c if j==0 else "#334964",width=3 if j==0 else 1)
  d.rectangle((48,320,48+int(540*(k+1)/32),324),fill=c)
  frames.append(im)
 frames[0].save("assets/gallery/"+slug+".gif",save_all=True,append_images=frames[1:],duration=90,loop=0,optimize=True)
