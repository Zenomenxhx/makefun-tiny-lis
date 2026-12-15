import glob,bisect
for l in[*open(p:=glob.glob('/i*/*')[0])][2::2]:
 t=[]
 for x in map(int,l.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=open(p.replace('in','out'),'a'))
