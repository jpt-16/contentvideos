import sys
from PIL import Image
name=sys.argv[1]; fs=[int(x) for x in sys.argv[2].split(',')]
w,h=288,512; cols=min(len(fs),6); rows=(len(fs)+cols-1)//cols
im=Image.new('RGB',(w*cols,h*rows))
for i,f in enumerate(fs):
    a=Image.open('build/%s/frame_%04d.png'%(name,f)).resize((w,h)); im.paste(a,((i%cols)*w,(i//cols)*h))
im.save('/tmp/claude-0/s/549728644804/scratchpad/sheet.png')
