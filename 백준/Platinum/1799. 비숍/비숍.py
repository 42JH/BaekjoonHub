import sys
input = sys.stdin.readline

n = int(input())
board = [list(map(int, input().split())) for _ in range(n)]

def solve(color):
	lines = []
	for s in range(2 * n - 1):
		line = []
		for i in range(n):
			j = s - i
			if 0 <= j < n and board[i][j] == 1 and (i + j) % 2 == color:
				line.append((i, j))
		if line:
			lines.append(line)

	used = [False] * (2 * n)
	best = 0

	def dfs(k, cnt):
		nonlocal best
		if cnt + len(lines) - k <= best:
			return
		if k == len(lines):
			best = cnt
			return
		for i, j in lines[k]:
			if not used[i - j + n]:
				used[i - j + n] = True
				dfs(k + 1, cnt + 1)
				used[i - j + n] = False
		dfs(k + 1, cnt)

	dfs(0, 0)
	return best

print(solve(0) + solve(1))
