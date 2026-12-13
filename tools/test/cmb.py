import sys
from PIL import Image
a=[Image.open('/tmp/s_'+n+'.png') for n in sys.argv[2:]]
h=max(i.height for i in a);w=sum(i.width for i in a)+20*(len(a)-1);c=Image.new('RGB',(w,h),'#888');x=0
for i in a:c.paste(i,(x,0));x+=i.width+20
c.save(sys.argv[1])
