import sys
input = sys.stdin.readline
INF = float('inf')

N, M = map(int, input().split())
dist = [[INF] * (N + 1) for _ in range(N + 1)]
longest = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
	dist[i][i] = 0
for _ in range(M):
	s, e, l = map(int, input().split())
	dist[s][e] = min(dist[s][e], l)
	dist[e][s] = min(dist[e][s], l)
	longest[s][e] = max(longest[s][e], l)
	longest[e][s] = max(longest[e][s], l)

for k in range(1, N + 1):
	for i in range(1, N + 1):
		for j in range(1, N + 1):
			if dist[i][j] > dist[i][k] + dist[k][j]:
				dist[i][j] = dist[i][k] + dist[k][j]

ans = INF
for s in range(1, N + 1):
	time = 0
	for i in range(1, N + 1):
		for j in range(i, N + 1):
			if longest[i][j] == 0:
				continue
			if time < dist[s][i] + dist[s][j] + longest[i][j]:
				time = dist[s][i] + dist[s][j] + longest[i][j]
	ans = min(ans, time)

print(ans / 2)
