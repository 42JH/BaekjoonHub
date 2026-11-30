import sys

data = sys.stdin.buffer.read().split()
n, m, q = int(data[0]), int(data[1]), int(data[2])
edges = [(int(data[3 + 2 * i]), int(data[4 + 2 * i])) for i in range(m)]
cut = [int(data[3 + 2 * m + i]) - 1 for i in range(q)]
removed = [False] * m
for c in cut:
	removed[c] = True

root = list(range(n + 1))
size = [1] * (n + 1)

def find(x):
	while root[x] != x:
		root[x] = root[root[x]]
		x = root[x]
	return x

def union(a, b):
	a, b = find(a), find(b)
	if a == b:
		return 0
	if size[a] < size[b]:
		a, b = b, a
	cost = size[a] * size[b]
	root[b] = a
	size[a] += size[b]
	return cost

for i in range(m):
	if not removed[i]:
		union(*edges[i])

total = 0
for c in reversed(cut):
	total += union(*edges[c])
print(total)
