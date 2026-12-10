import sys
from collections import deque
input = sys.stdin.readline

def add_edge(u, v, c):
	graph[u].append(len(edges))
	edges.append([v, c])
	graph[v].append(len(edges))
	edges.append([u, 0])

def bfs():
	prev = [-1] * (n * m * 2)
	visited = [False] * (n * m * 2)
	visited[source] = True
	q = deque([source])
	while q:
		x = q.popleft()
		if x == sink:
			break
		for idx in graph[x]:
			y, c = edges[idx]
			if c > 0 and not visited[y]:
				visited[y] = True
				prev[y] = idx
				q.append(y)
	if not visited[sink]:
		return False
	x = sink
	while x != source:
		idx = prev[x]
		edges[idx][1] -= 1
		edges[idx ^ 1][1] += 1
		x = edges[idx ^ 1][0]
	return True

n, m = map(int, input().split())
board = [input().strip() for _ in range(n)]
graph = [[] for _ in range(n * m * 2)]
edges = []
INF = 10 ** 9
dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]
adjacent = False
for i in range(n):
	for j in range(m):
		if board[i][j] == '#':
			continue
		cur = (i * m + j) * 2
		if board[i][j] == 'K':
			source = cur + 1
		elif board[i][j] == 'H':
			sink = cur
		else:
			add_edge(cur, cur + 1, 1)
		for d in range(4):
			ni = i + dx[d]
			nj = j + dy[d]
			if ni < 0 or ni >= n or nj < 0 or nj >= m or board[ni][nj] == '#':
				continue
			if board[i][j] == 'K' and board[ni][nj] == 'H':
				adjacent = True
			add_edge(cur + 1, (ni * m + nj) * 2, INF)

if adjacent:
	print(-1)
else:
	ans = 0
	while bfs():
		ans += 1
	print(ans)
