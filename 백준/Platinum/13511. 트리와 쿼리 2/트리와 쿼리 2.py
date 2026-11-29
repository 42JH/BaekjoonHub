import sys
from collections import deque
input = sys.stdin.readline
LOG = 17

n = int(input())
graph = [[] for _ in range(n + 1)]
for _ in range(n - 1):
	u, v, w = map(int, input().split())
	graph[u].append((v, w))
	graph[v].append((u, w))

parent = [[0] * (n + 1) for _ in range(LOG)]
depth = [-1] * (n + 1)
dist = [0] * (n + 1)
depth[1] = 0
q = deque([1])
while q:
	x = q.popleft()
	for y, w in graph[x]:
		if depth[y] == -1:
			depth[y] = depth[x] + 1
			dist[y] = dist[x] + w
			parent[0][y] = x
			q.append(y)

for i in range(1, LOG):
	for j in range(1, n + 1):
		parent[i][j] = parent[i - 1][parent[i - 1][j]]

def lift(x, k):
	for i in range(LOG):
		if k >> i & 1:
			x = parent[i][x]
	return x

def lca(a, b):
	if depth[a] > depth[b]:
		a, b = b, a
	b = lift(b, depth[b] - depth[a])
	if a == b:
		return a
	for i in range(LOG - 1, -1, -1):
		if parent[i][a] != parent[i][b]:
			a = parent[i][a]
			b = parent[i][b]
	return parent[0][a]

m = int(input())
ans = []
for _ in range(m):
	q = list(map(int, input().split()))
	u, v = q[1], q[2]
	l = lca(u, v)
	if q[0] == 1:
		ans.append(dist[u] + dist[v] - 2 * dist[l])
	else:
		k = q[3]
		left = depth[u] - depth[l] + 1
		if k <= left:
			ans.append(lift(u, k - 1))
		else:
			total = left + depth[v] - depth[l]
			ans.append(lift(v, total - k))
print('\n'.join(map(str, ans)))
