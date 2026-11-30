import sys
import heapq
from collections import deque
INF = float('inf')

data = sys.stdin.buffer.read().split()
idx = 0

def dijkstra(n, graph, removed, s):
	dist = [INF] * n
	dist[s] = 0
	pq = [(0, s)]
	while pq:
		d, x = heapq.heappop(pq)
		if d > dist[x]:
			continue
		for y, w in graph[x]:
			if (x, y) in removed:
				continue
			if d + w < dist[y]:
				dist[y] = d + w
				heapq.heappush(pq, (d + w, y))
	return dist

out = []
while True:
	n, m = int(data[idx]), int(data[idx + 1])
	idx += 2
	if n == 0 and m == 0:
		break
	s, d = int(data[idx]), int(data[idx + 1])
	idx += 2
	graph = [[] for _ in range(n)]
	rev = [[] for _ in range(n)]
	for _ in range(m):
		u, v, p = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
		idx += 3
		graph[u].append((v, p))
		rev[v].append((u, p))

	dist = dijkstra(n, graph, set(), s)
	removed = set()
	if dist[d] != INF:
		seen = [False] * n
		seen[d] = True
		q = deque([d])
		while q:
			y = q.popleft()
			for x, w in rev[y]:
				if dist[x] + w == dist[y]:
					removed.add((x, y))
					if not seen[x]:
						seen[x] = True
						q.append(x)
	dist2 = dijkstra(n, graph, removed, s)
	out.append(dist2[d] if dist2[d] != INF else -1)
print('\n'.join(map(str, out)))
