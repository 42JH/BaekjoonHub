import sys
input = sys.stdin.readline

n, m = map(int, input().split())
want = [[]]
for _ in range(n):
	want.append(list(map(int, input().split()))[1:])

barn = [0] * (m + 1)

def dfs(cow):
	for b in want[cow]:
		if visited[b]:
			continue
		visited[b] = True
		if barn[b] == 0 or dfs(barn[b]):
			barn[b] = cow
			return True
	return False

ans = 0
for cow in range(1, n + 1):
	visited = [False] * (m + 1)
	if dfs(cow):
		ans += 1
print(ans)
