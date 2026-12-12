import sys, glob
from PIL import Image
d, out, pre = sys.argv[1], sys.argv[2], sys.argv[3]
fs = sorted(glob.glob(f'{d}/{pre}*.png')); w, h = 216, 384; cols = 7; rows = (len(fs)+cols-1)//cols
im = Image.new('RGB', (cols*w, rows*h), 'white')
for i, f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((w, h)), ((i % cols)*w, (i//cols)*h))
im.save(out)
