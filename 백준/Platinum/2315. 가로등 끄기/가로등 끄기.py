import sys
sys.setrecursionlimit(10 ** 6)
input = sys.stdin.readline
INF = float('inf')

def go(left, right, where):
	if left == 1 and right == N:
		return 0
	if dp[where][left][right] != -1:
		return dp[where][left][right]

	if where == 0:
		now = pos[left]
	else:
		now = pos[right]
	remain = total - (psum[right] - psum[left - 1])

	result = INF
	if left > 1:
		result = min(result, go(left - 1, right, 0) + (now - pos[left - 1]) * remain)
	if right < N:
		result = min(result, go(left, right + 1, 1) + (pos[right + 1] - now) * remain)

	dp[where][left][right] = result
	return result

N, M = map(int, input().split())
pos = [0] * (N + 1)
psum = [0] * (N + 1)
for i in range(1, N + 1):
	d, w = map(int, input().split())
	pos[i] = d
	psum[i] = psum[i - 1] + w
total = psum[N]

dp = [[[-1] * (N + 1) for _ in range(N + 1)] for _ in range(2)]
print(go(M, M, 0))
