import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
	n, m = map(int, input().split())
	room = [input().strip() for _ in range(n)]
	masks = []
	for mask in range(1 << m):
		if mask & (mask << 1):
			continue
		masks.append(mask)
	dp = [[-1] * (1 << m) for _ in range(n + 1)]
	dp[0][0] = 0
	for i in range(1, n + 1):
		broken = 0
		for j in range(m):
			if room[i - 1][j] == 'x':
				broken |= 1 << j
		for cur in masks:
			if cur & broken:
				continue
			cnt = bin(cur).count('1')
			for prev in masks:
				if dp[i - 1][prev] == -1:
					continue
				if cur & (prev << 1) or cur & (prev >> 1):
					continue
				dp[i][cur] = max(dp[i][cur], dp[i - 1][prev] + cnt)
	print(max(dp[n]))
