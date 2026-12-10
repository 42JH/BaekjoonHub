import sys
import math
input = sys.stdin.readline

def ccw(a, b, c):
	return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

n, l = map(int, input().split())
pts = [tuple(map(int, input().split())) for _ in range(n)]
pts.sort()
lower = []
for p in pts:
	while len(lower) >= 2 and ccw(lower[-2], lower[-1], p) <= 0:
		lower.pop()
	lower.append(p)
upper = []
for p in reversed(pts):
	while len(upper) >= 2 and ccw(upper[-2], upper[-1], p) <= 0:
		upper.pop()
	upper.append(p)
hull = lower[:-1] + upper[:-1]
ans = 2 * math.pi * l
for i in range(len(hull)):
	a = hull[i]
	b = hull[(i + 1) % len(hull)]
	ans += math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
print(round(ans))
