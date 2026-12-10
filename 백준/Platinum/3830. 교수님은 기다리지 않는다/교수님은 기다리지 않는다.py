import sys
sys.setrecursionlimit(10 ** 6)
input = sys.stdin.readline

def find(x):
	if parent[x] == x:
		return x
	root = find(parent[x])
	dist[x] += dist[parent[x]]
	parent[x] = root
	return root

while True:
	n, m = map(int, input().split())
	if n == 0 and m == 0:
		break
	parent = [i for i in range(n + 1)]
	dist = [0] * (n + 1)
	for _ in range(m):
		q = input().split()
		a = int(q[1])
		b = int(q[2])
		ra = find(a)
		rb = find(b)
		if q[0] == '!':
			w = int(q[3])
			if ra != rb:
				parent[rb] = ra
				dist[rb] = dist[a] + w - dist[b]
		else:
			if ra != rb:
				print('UNKNOWN')
			else:
				print(dist[b] - dist[a])
