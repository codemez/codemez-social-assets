"""Usage: python3 make_post.py <photo> <output.jpg>  -> 1080x1350 branded post image."""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
F='/usr/share/fonts/truetype/google-fonts/Poppins-'
f=lambda w,s:ImageFont.truetype(F+w+'.ttf',s)
c=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB')
im=Image.new('RGB',(1080,1350),'#6B2A10'); d=ImageDraw.Draw(im)
k=min(1000/c.width,1158/c.height); W,H=round(c.width*k),round(c.height*k)
c=c.resize((W,H),Image.LANCZOS); x=(1080-W)//2; y=(1222-H)//2
d.rectangle((x-12,y-12,x+W+11,y+H+11),fill='#FBF3E6'); d.rectangle((x-5,y-5,x+W+4,y+H+4),fill='#C98A3C')
im.paste(c,(x,y))
d.rectangle((0,1222,1080,1350),fill='#FBF3E6')
d.text((48,1268),'Dinesh Mehandi Wala',font=f('Bold',40),fill='#5A2208',anchor='lm')
d.text((48,1314),'Bridal Mehndi Artist, Delhi',font=f('Medium',26),fill='#8A3B12',anchor='lm')
d.text((1032,1268),'For bookings',font=f('Medium',26),fill='#8A3B12',anchor='rm')
d.text((1032,1310),'+91 86308 62470',font=f('Bold',34),fill='#5A2208',anchor='rm')
im.save(sys.argv[2],quality=93); print(im.size)
