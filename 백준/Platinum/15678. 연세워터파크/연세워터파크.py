import sys
from collections import deque

data = sys.stdin.buffer.read().split()
n, d = int(data[0]), int(data[1])
k = list(map(int, data[2:n + 2]))

dp = [0] * n
dq = deque()
for i in range(n):
	if dq and dq[0] < i - d:
		dq.popleft()
	best = dp[dq[0]] if dq else 0
	dp[i] = k[i] + max(best, 0)
	while dq and dp[dq[-1]] <= dp[i]:
		dq.pop()
	dq.append(i)
print(max(dp))
