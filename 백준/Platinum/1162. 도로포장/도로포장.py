import sys
import heapq
input = sys.stdin.readline
INF = float('inf')

n, m, k = map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
	a, b, c = map(int, input().split())
	graph[a].append((b, c))
	graph[b].append((a, c))

dist = [[INF] * (n + 1) for _ in range(k + 1)]
dist[0][1] = 0
pq = [(0, 1, 0)]
while pq:
	d, x, used = heapq.heappop(pq)
	if d > dist[used][x]:
		continue
	for y, c in graph[x]:
		if d + c < dist[used][y]:
			dist[used][y] = d + c
			heapq.heappush(pq, (d + c, y, used))
		if used < k and d < dist[used + 1][y]:
			dist[used + 1][y] = d
			heapq.heappush(pq, (d, y, used + 1))

print(min(dist[i][n] for i in range(k + 1)))
