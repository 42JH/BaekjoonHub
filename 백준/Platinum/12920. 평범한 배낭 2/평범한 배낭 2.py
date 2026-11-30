import sys
input = sys.stdin.readline

n, m = map(int, input().split())
items = []
for _ in range(n):
	v, c, k = map(int, input().split())
	t = 1
	while k > 0:
		take = min(t, k)
		items.append((v * take, c * take))
		k -= take
		t *= 2

dp = [0] * (m + 1)
for w, c in items:
	for j in range(m, w - 1, -1):
		if dp[j - w] + c > dp[j]:
			dp[j] = dp[j - w] + c
print(dp[m])