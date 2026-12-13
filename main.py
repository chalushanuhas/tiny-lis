import bisect,glob;m,=glob.glob('/input/*');o=open(m.replace('in','out'),'w');next(p:=map(int,open(m).read().split()))
for a in p:
 i=[]
 while a:a-=1;l=next(p);t=bisect.bisect(i,l-1);i[t:t+1]=l,
 print(len(i),file=o)