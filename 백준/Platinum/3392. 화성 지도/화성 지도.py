import sys
input = sys.stdin.readline
MAX = 30000

def update(node, start, end, left, right, val):
	if right < start or end < left:
		return
	if left <= start and end <= right:
		cnt[node] += val
	else:
		mid = (start + end) // 2
		update(node * 2, start, mid, left, right, val)
		update(node * 2 + 1, mid + 1, end, left, right, val)

	if cnt[node] > 0:
		tree[node] = end - start + 1
	elif start == end:
		tree[node] = 0
	else:
		tree[node] = tree[node * 2] + tree[node * 2 + 1]

N = int(input())
lines = []
for _ in range(N):
	x1, y1, x2, y2 = map(int, input().split())
	lines.append((x1, y1, y2, 1))
	lines.append((x2, y1, y2, -1))
lines.sort()

cnt = [0] * (MAX * 4)
tree = [0] * (MAX * 4)
ans = 0
prev = lines[0][0]
for x, y1, y2, val in lines:
	ans += (x - prev) * tree[1]
	update(1, 0, MAX - 1, y1, y2 - 1, val)
	prev = x

print(ans)
