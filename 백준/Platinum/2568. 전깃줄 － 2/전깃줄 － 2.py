import sys
from bisect import bisect_left

data = sys.stdin.buffer.read().split()
n = int(data[0])
wires = sorted((int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n))
b = [w[1] for w in wires]

tails = []
tail_idx = []
prev = [-1] * n
for i, x in enumerate(b):
	k = bisect_left(tails, x)
	if k == len(tails):
		tails.append(x)
		tail_idx.append(i)
	else:
		tails[k] = x
		tail_idx[k] = i
	prev[i] = tail_idx[k - 1] if k > 0 else -1

keep = [False] * n
i = tail_idx[-1]
while i != -1:
	keep[i] = True
	i = prev[i]

removed = [wires[i][0] for i in range(n) if not keep[i]]
print(len(removed))
print('\n'.join(map(str, removed)))
