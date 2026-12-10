import sys
from functools import cmp_to_key
input = sys.stdin.readline

def ccw(a, b, c):
	return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

def dist(a, b):
	return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

def compare(a, b):
	v = ccw(base, a, b)
	if v > 0:
		return -1
	if v < 0:
		return 1
	return dist(base, a) - dist(base, b)

t = int(input())
for _ in range(t):
	data = list(map(int, input().split()))
	n = data[0]
	pts = []
	for i in range(n):
		pts.append((data[2 * i + 1], data[2 * i + 2], i))
	pts.sort(key=lambda p: (p[1], p[0]))
	base = pts[0]
	rest = sorted(pts[1:], key=cmp_to_key(compare))
	i = len(rest) - 1
	while i > 0 and ccw(base, rest[i - 1], rest[i]) == 0:
		i -= 1
	rest[i:] = rest[i:][::-1]
	print(base[2], *[p[2] for p in rest])
