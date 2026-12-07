import sys
input = sys.stdin.readline

n, k = map(int, input().split())
size = 1
while size < n:
	size *= 2
tree = [0] * (size * 2)
for i in range(n):
	tree[size + i] = 1
for i in range(size - 1, 0, -1):
	tree[i] = tree[i * 2] + tree[i * 2 + 1]

ans = []
idx = 0
for i in range(n):
	idx = (idx + k - 1) % (n - i)
	rest = idx + 1
	node = 1
	while node < size:
		tree[node] -= 1
		if rest <= tree[node * 2]:
			node = node * 2
		else:
			rest -= tree[node * 2]
			node = node * 2 + 1
	tree[node] -= 1
	ans.append(node - size + 1)
print('<' + ', '.join(map(str, ans)) + '>')
