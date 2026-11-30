import sys
import heapq

data = sys.stdin.buffer.read().split()
n, m, k = int(data[0]), int(data[1]), int(data[2])
graph = [[] for _ in range(n + 1)]
for i in range(m):
	a, b, c = int(data[3 + 3 * i]), int(data[4 + 3 * i]), int(data[5 + 3 * i])
	graph[a].append((b, c))

dist = [[] for _ in range(n + 1)]
heapq.heappush(dist[1], 0)
pq = [(0, 1)]
while pq:
	d, x = heapq.heappop(pq)
	for y, c in graph[x]:
		nd = d + c
		if len(dist[y]) < k:
			heapq.heappush(dist[y], -nd)
			heapq.heappush(pq, (nd, y))
		elif -dist[y][0] > nd:
			heapq.heapreplace(dist[y], -nd)
			heapq.heappush(pq, (nd, y))

out = []
for i in range(1, n + 1):
	out.append(-dist[i][0] if len(dist[i]) == k else -1)
print('\n'.join(map(str, out)))
