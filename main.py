import glob,bisect;f,=glob.glob('/input/*')
g=open(f.replace('in','out'),'w')
next(a:=map(int,open(f).read().split()))
for n in a:
 t=[]
 for x in map(next,[a]*n):j=bisect.bisect(t,x-1);t[j:j+1]=x,
 print(len(t),file=g)