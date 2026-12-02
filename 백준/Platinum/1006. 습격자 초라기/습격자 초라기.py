import sys
input = sys.stdin.readline
INF = float('inf')

def run(a, b, c, start):
	for i in range(start, n):
		a[i + 1] = min(b[i] + 1, c[i] + 1)
		if inner[i] + outer[i] <= w:
			a[i + 1] = min(a[i + 1], a[i] + 1)
		if i > 0 and inner[i - 1] + inner[i] <= w and outer[i - 1] + outer[i] <= w:
			a[i + 1] = min(a[i + 1], a[i - 1] + 2)
		if i < n - 1:
			b[i + 1] = a[i + 1] + 1
			if inner[i] + inner[i + 1] <= w:
				b[i + 1] = min(b[i + 1], c[i] + 1)
			c[i + 1] = a[i + 1] + 1
			if outer[i] + outer[i + 1] <= w:
				c[i + 1] = min(c[i + 1], b[i] + 1)

t = int(input())
for _ in range(t):
	n, w = map(int, input().split())
	inner = list(map(int, input().split()))
	outer = list(map(int, input().split()))

	if n == 1:
		print(1 if inner[0] + outer[0] <= w else 2)
		continue

	a = [INF] * (n + 1)
	b = [INF] * (n + 1)
	c = [INF] * (n + 1)
	a[0], b[0], c[0] = 0, 1, 1
	run(a, b, c, 0)
	ans = a[n]

	if inner[0] + inner[n - 1] <= w:
		a = [INF] * (n + 1)
		b = [INF] * (n + 1)
		c = [INF] * (n + 1)
		b[0] = 1
		run(a, b, c, 0)
		ans = min(ans, c[n - 1])

	if outer[0] + outer[n - 1] <= w:
		a = [INF] * (n + 1)
		b = [INF] * (n + 1)
		c = [INF] * (n + 1)
		c[0] = 1
		run(a, b, c, 0)
		ans = min(ans, b[n - 1])

	if inner[0] + inner[n - 1] <= w and outer[0] + outer[n - 1] <= w:
		a = [INF] * (n + 1)
		b = [INF] * (n + 1)
		c = [INF] * (n + 1)
		a[1] = 2
		b[1] = 3
		c[1] = 3
		run(a, b, c, 1)
		ans = min(ans, a[n - 1])

	print(ans)
