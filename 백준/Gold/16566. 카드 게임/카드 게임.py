import sys
from bisect import bisect_right
from itertools import compress

data = sys.stdin.buffer.read().split()
n, m, k = int(data[0]), int(data[1]), int(data[2])
owned = bytearray(n + 1)
for c in data[3:3 + m]:
	owned[int(c)] = 1
cards = list(compress(range(n + 1), owned))

parent = {}

def find(i):
	path = []
	while i in parent:
		path.append(i)
		i = parent[i]
	for j in path:
		parent[j] = i
	return i

ans = []
for x in data[3 + m:3 + m + k]:
	i = find(bisect_right(cards, int(x)))
	ans.append(cards[i])
	parent[i] = i + 1
print('\n'.join(map(str, ans)))
