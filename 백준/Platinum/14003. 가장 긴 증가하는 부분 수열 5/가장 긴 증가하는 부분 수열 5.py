import sys
from bisect import bisect_left

data = sys.stdin.buffer.read().split()
n = int(data[0])
a = list(map(int, data[1:n + 1]))

tails = []
tail_idx = []
prev = [-1] * n
for i, x in enumerate(a):
	k = bisect_left(tails, x)
	if k == len(tails):
		tails.append(x)
		tail_idx.append(i)
	else:
		tails[k] = x
		tail_idx[k] = i
	prev[i] = tail_idx[k - 1] if k > 0 else -1

res = []
i = tail_idx[-1]
while i != -1:
	res.append(a[i])
	i = prev[i]
res.reverse()
print(len(res))
print(*res)
