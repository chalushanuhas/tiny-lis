from os import listdir;from bisect import bisect_left as b
f=listdir('/input')[0];a=map(int,open('/input/'+f).read().split());o=''
for _ in[0]*next(a):
 t=[]
 for x in map(next,[a]*next(a)):j=b(t,x);t[j:j+1]=x,
 o+=str(len(t))+'\n'
open('/output/'+f[:-3]+'.out','w').write(o)
