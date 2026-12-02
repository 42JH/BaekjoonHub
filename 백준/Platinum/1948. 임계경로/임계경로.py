import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
m = int(input())
graph = [[] for _ in range(n + 1)]
rev = [[] for _ in range(n + 1)]
indeg = [0] * (n + 1)
for _ in range(m):
	u, v, w = map(int, input().split())
	graph[u].append((v, w))
	rev[v].append((u, w))
	indeg[v] += 1
s, t = map(int, input().split())

dist = [0] * (n + 1)
q = deque([s])
while q:
	x = q.popleft()
	for y, w in graph[x]:
		dist[y] = max(dist[y], dist[x] + w)
		indeg[y] -= 1
		if indeg[y] == 0:
			q.append(y)

cnt = 0
visited = [False] * (n + 1)
visited[t] = True
q = deque([t])
while q:
	y = q.popleft()
	for x, w in rev[y]:
		if dist[x] + w == dist[y]:
			cnt += 1
			if not visited[x]:
				visited[x] = True
				q.append(x)
print(dist[t])
print(cnt)
