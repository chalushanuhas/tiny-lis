
import bisect, glob
b, = glob.glob('/input/*')
out = open(b.replace('in', 'out'), 'w')
n = map(int, open(b).read().split())
next(n)
for row in n:
    rows = []
    for start in range(row):
        total = next(n)
        start = bisect.bisect(rows, total - 1)
        rows[start:start + 1] = total,
    print(len(rows), file = out)