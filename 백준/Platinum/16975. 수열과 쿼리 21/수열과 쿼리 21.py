import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
tree = [0] * (n + 2)

def update(i, d):
	while i <= n:
		tree[i] += d
		i += i & -i

def get(i):
	res = 0
	while i > 0:
		res += tree[i]
		i -= i & -i
	return res

m = int(input())
ans = []
for _ in range(m):
	q = list(map(int, input().split()))
	if q[0] == 1:
		update(q[1], q[3])
		update(q[2] + 1, -q[3])
	else:
		ans.append(a[q[1] - 1] + get(q[1]))
print('\n'.join(map(str, ans)))
