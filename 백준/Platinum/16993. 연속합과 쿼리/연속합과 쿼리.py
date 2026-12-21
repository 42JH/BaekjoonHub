import sys
input = sys.stdin.readline
INF = float('inf')

def merge(a, b):
	total = a[0] + b[0]
	lmax = max(a[1], a[0] + b[1])
	rmax = max(b[2], b[0] + a[2])
	best = max(a[3], b[3], a[2] + b[1])
	return (total, lmax, rmax, best)

def init(node, start, end):
	if start == end:
		tree[node] = (arr[start], arr[start], arr[start], arr[start])
		return
	mid = (start + end) // 2
	init(node * 2, start, mid)
	init(node * 2 + 1, mid + 1, end)
	tree[node] = merge(tree[node * 2], tree[node * 2 + 1])

def query(node, start, end, left, right):
	if right < start or end < left:
		return (0, -INF, -INF, -INF)
	if left <= start and end <= right:
		return tree[node]
	mid = (start + end) // 2
	a = query(node * 2, start, mid, left, right)
	b = query(node * 2 + 1, mid + 1, end, left, right)
	return merge(a, b)

N = int(input())
arr = [0] + list(map(int, input().split()))
tree = [0] * (N * 4)
init(1, 1, N)

M = int(input())
for _ in range(M):
	i, j = map(int, input().split())
	print(query(1, 1, N, i, j)[3])
