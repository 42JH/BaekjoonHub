import sys
input = sys.stdin.readline

def ccw(a, b, c):
	v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
	if v > 0:
		return 1
	if v < 0:
		return -1
	return 0

def cross(l1, l2):
	a, b = l1
	c, d = l2
	ab = ccw(a, b, c) * ccw(a, b, d)
	cd = ccw(c, d, a) * ccw(c, d, b)
	if ab == 0 and cd == 0:
		if a > b:
			a, b = b, a
		if c > d:
			c, d = d, c
		return c <= b and a <= d
	return ab <= 0 and cd <= 0

def find(x):
	while parent[x] != x:
		parent[x] = parent[parent[x]]
		x = parent[x]
	return x

n = int(input())
lines = []
for _ in range(n):
	x1, y1, x2, y2 = map(int, input().split())
	lines.append(((x1, y1), (x2, y2)))

parent = list(range(n))
for i in range(n):
	for j in range(i + 1, n):
		if find(i) != find(j) and cross(lines[i], lines[j]):
			parent[find(i)] = find(j)

cnt = {}
for i in range(n):
	r = find(i)
	cnt[r] = cnt.get(r, 0) + 1
print(len(cnt))
print(max(cnt.values()))
