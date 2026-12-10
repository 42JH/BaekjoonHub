import sys
input = sys.stdin.readline
MOD = 9901

n, m = map(int, input().split())
cur = [0] * (1 << m)
nxt = [0] * (1 << m)
nxt2 = [0] * (1 << m)
cur[0] = 1
for num in range(n * m):
	for state in range(1 << m):
		v = cur[state] % MOD
		if v == 0:
			continue
		if state & 1:
			nxt[state >> 1] += v
		else:
			nxt[(state >> 1) | (1 << (m - 1))] += v
			if num % m != m - 1 and (state & 2) == 0:
				nxt2[state >> 2] += v
	cur = nxt
	nxt = nxt2
	nxt2 = [0] * (1 << m)
print(cur[0] % MOD)
