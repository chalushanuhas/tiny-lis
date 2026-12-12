import glob,bisect;f,=glob.glob('/input/*')
g=open(f.replace('in','out'),'w')
exec("t=[]\nfor x in map(next,[a]*next(a)):j=bisect.bisect(t,x-1);t[j:j+1]=x,\nprint(len(t),file=g);"*next(a:=map(int,open(f).read().split())))