import sys
from collections import deque
input = sys.stdin.readline
INF = float('inf')

def bfs(s):
	visited = [False] * N
	visited[s] = True
	q = deque([s])
	while q:
		now = q.popleft()
		for nxt in graph[now]:
			if not visited[nxt]:
				visited[nxt] = True
				q.append(nxt)
	return visited[end]

N, start, end, M = map(int, input().split())
edges = []
graph = [[] for _ in range(N)]
for _ in range(M):
	a, b, c = map(int, input().split())
	edges.append((a, b, c))
	graph[a].append(b)
money = list(map(int, input().split()))

dist = [-INF] * N
dist[start] = money[start]
gee = False
for i in range(N):
	for a, b, c in edges:
		if dist[a] == -INF:
			continue
		if dist[b] < dist[a] - c + money[b]:
			dist[b] = dist[a] - c + money[b]
			if i == N - 1 and bfs(b):
				gee = True

if dist[end] == -INF:
	print('gg')
elif gee:
	print('Gee')
else:
	print(dist[end])
