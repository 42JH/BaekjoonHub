import sys

data = sys.stdin.buffer.read().split()
n, q = int(data[0]), int(data[1])
parent = [0, 0] + [int(data[2 + i]) for i in range(n - 1)]
ops = []
idx = n + 1
for _ in range(n - 1 + q):
	if data[idx] == b'0':
		ops.append((0, int(data[idx + 1]), 0))
		idx += 2
	else:
		ops.append((1, int(data[idx + 1]), int(data[idx + 2])))
		idx += 3

root = list(range(n + 1))

def find(x):
	while root[x] != x:
		root[x] = root[root[x]]
		x = root[x]
	return x

ans = []
for t, b, c in reversed(ops):
	if t == 0:
		root[find(b)] = find(parent[b])
	else:
		ans.append('YES' if find(b) == find(c) else 'NO')
print('\n'.join(reversed(ans)))
