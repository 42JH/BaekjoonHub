import sys
input = sys.stdin.readline

def ccw(a, b, c):
	return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

def convex_hull(points):
	points.sort()
	lower = []
	for p in points:
		while len(lower) >= 2 and ccw(lower[-2], lower[-1], p) <= 0:
			lower.pop()
		lower.append(p)
	upper = []
	for p in points[::-1]:
		while len(upper) >= 2 and ccw(upper[-2], upper[-1], p) <= 0:
			upper.pop()
		upper.append(p)
	return lower[:-1] + upper[:-1]

def inside(hull):
	for i in range(len(hull)):
		if ccw(hull[i - 1], hull[i], prison) <= 0:
			return False
	return True

N, px, py = map(int, input().split())
prison = (px, py)
points = []
for _ in range(N):
	x, y = map(int, input().split())
	points.append((x, y))

ans = 0
while len(points) >= 3:
	hull = convex_hull(points)
	if not inside(hull):
		break
	ans += 1
	used = set(hull)
	rest = []
	for p in points:
		if p not in used:
			rest.append(p)
	points = rest

print(ans)
