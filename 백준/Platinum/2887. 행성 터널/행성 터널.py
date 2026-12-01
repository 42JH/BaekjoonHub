import sys
input = sys.stdin.readline

n = int(input())
planets = []
for i in range(n):
	x, y, z = map(int, input().split())
	planets.append((x, y, z, i))

edges = []
for k in range(3):
	planets.sort(key=lambda p: p[k])
	for i in range(n - 1):
		a, b = planets[i], planets[i + 1]
		edges.append((b[k] - a[k], a[3], b[3]))
edges.sort()

parent = list(range(n))

def find(x):
	while parent[x] != x:
		parent[x] = parent[parent[x]]
		x = parent[x]
	return x

ans = 0
for cost, a, b in edges:
	a, b = find(a), find(b)
	if a != b:
		parent[a] = b
		ans += cost
print(ans)
