import sys
input = sys.stdin.readline

def dfs(x):
	for y in graph[x]:
		if visited[y]:
			continue
		visited[y] = True
		if match[y] == -1 or dfs(match[y]):
			match[y] = x
			return True
	return False

T = int(input())
for _ in range(T):
	C, D, V = map(int, input().split())
	cat = []
	dog = []
	for _ in range(V):
		a, b = input().split()
		if a[0] == 'C':
			cat.append((a, b))
		else:
			dog.append((a, b))

	graph = [[] for _ in range(len(cat))]
	for i in range(len(cat)):
		for j in range(len(dog)):
			if cat[i][0] == dog[j][1] or cat[i][1] == dog[j][0]:
				graph[i].append(j)

	match = [-1] * len(dog)
	cnt = 0
	for i in range(len(cat)):
		visited = [False] * len(dog)
		if dfs(i):
			cnt += 1
	print(V - cnt)
