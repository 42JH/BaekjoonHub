import sys

data = sys.stdin.buffer.read().split()
n = int(data[0])
graph = [[] for _ in range(n + 1)]
for i in range(n - 1):
	u, v = int(data[1 + 2 * i]), int(data[2 + 2 * i])
	graph[u].append(v)
	graph[v].append(u)

depth = [0] * (n + 1)
first = [0] * (n + 1)
euler = []
visited = [False] * (n + 1)
visited[1] = True
stack = [1]
its = [iter(graph[1])]
first[1] = 0
euler.append(1)
while its:
	for y in its[-1]:
		if not visited[y]:
			visited[y] = True
			depth[y] = depth[stack[-1]] + 1
			first[y] = len(euler)
			euler.append(y)
			stack.append(y)
			its.append(iter(graph[y]))
			break
	else:
		its.pop()
		stack.pop()
		if stack:
			euler.append(stack[-1])

table = [euler]
k = 1
while 2 * k <= len(euler):
	prev = table[-1]
	table.append([a if depth[a] < depth[b] else b for a, b in zip(prev, prev[k:])])
	k *= 2

def lca(u, v):
	l, r = first[u], first[v]
	if l > r:
		l, r = r, l
	j = (r - l + 1).bit_length() - 1
	a = table[j][l]
	b = table[j][r - (1 << j) + 1]
	return a if depth[a] < depth[b] else b

m = int(data[2 * n - 1])
ans = []
p = 2 * n
for _ in range(m):
	r, u, v = int(data[p]), int(data[p + 1]), int(data[p + 2])
	p += 3
	x, y, z = lca(u, v), lca(r, u), lca(r, v)
	best = x
	if depth[y] > depth[best]:
		best = y
	if depth[z] > depth[best]:
		best = z
	ans.append(best)
print('\n'.join(map(str, ans)))
