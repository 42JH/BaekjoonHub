import sys
input = sys.stdin.readline

def update(i, diff):
	while i <= N:
		tree[i] += diff
		i += i & -i

def query(i):
	result = 0
	while i > 0:
		result += tree[i]
		i -= i & -i
	return result

N = int(input())
pos = [0] * (N + 1)
tree = [0] * (N + 1)
for i in range(1, N + 1):
	num = int(input())
	pos[num] = i
	update(i, 1)

left = 1
right = N
for i in range(N):
	if i % 2 == 0:
		print(query(pos[left] - 1))
		update(pos[left], -1)
		left += 1
	else:
		print(query(N) - query(pos[right]))
		update(pos[right], -1)
		right -= 1
