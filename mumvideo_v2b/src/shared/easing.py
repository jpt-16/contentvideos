import math
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def out3(p): p=clamp(p); return 1-(1-p)**3
def back(p,s=1.6): p=clamp(p); return 1+(s+1)*(p-1)**3+s*(p-1)**2
