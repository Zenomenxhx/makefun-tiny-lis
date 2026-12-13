import glob,bisect
f,=glob.glob('/input/*')
g=open(f'/output/{f[7:-3]}.out','w')
for b in[*open(f)][2::2]:
 p=[]
 for x in map(int,b.split()):j=bisect.bisect(p,x-1);p[j:j+1]=x,
 print(len(p),file=g)
