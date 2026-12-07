import sys
input = sys.stdin.readline

def update(i):
	while i <= m:
		tree[i] += 1
		i += i & -i

def query(i):
	s = 0
	while i > 0:
		s += tree[i]
		i -= i & -i
	return s

t = int(input())
for _ in range(t):
	n = int(input())
	pts = [tuple(map(int, input().split())) for _ in range(n)]
	ys = sorted(set(p[1] for p in pts))
	rank = {}
	for i in range(len(ys)):
		rank[ys[i]] = i + 1
	m = len(ys)
	tree = [0] * (m + 1)
	pts.sort(key=lambda p: (p[0], -p[1]))
	ans = 0
	for i in range(n):
		r = rank[pts[i][1]]
		ans += i - query(r - 1)
		update(r)
	print(ans)
