import sys
from collections import deque
input = sys.stdin.readline

n, p = map(int, input().split())
V = 2 * n + 1
graph = [[] for _ in range(V)]
to = []
cap = []

def add_edge(u, v, c):
	graph[u].append(len(to))
	to.append(v)
	cap.append(c)
	graph[v].append(len(to))
	to.append(u)
	cap.append(0)

for v in range(1, n + 1):
	add_edge(v, v + n, 1 if v > 2 else n)
for _ in range(p):
	a, b = map(int, input().split())
	add_edge(a + n, b, 1)
	add_edge(b + n, a, 1)

src, sink = 1 + n, 2
total = 0
while True:
	prev = [-1] * V
	seen = [False] * V
	seen[src] = True
	q = deque([src])
	while q and not seen[sink]:
		x = q.popleft()
		for e in graph[x]:
			if cap[e] > 0 and not seen[to[e]]:
				seen[to[e]] = True
				prev[to[e]] = e
				q.append(to[e])
	if not seen[sink]:
		break
	v = sink
	while v != src:
		e = prev[v]
		cap[e] -= 1
		cap[e ^ 1] += 1
		v = to[e ^ 1]
	total += 1
print(total)
