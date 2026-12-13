import sys
input = sys.stdin.readline

def update(i):
	while i <= N:
		tree[i] += 1
		i += i & -i

def query(i):
	result = 0
	while i > 0:
		result += tree[i]
		i -= i & -i
	return result

N = int(input())
arr = list(map(int, input().split()))

big = [0] * N
tree = [0] * (N + 1)
for i in range(N):
	big[i] = i - query(arr[i])
	update(arr[i])

small = [0] * N
tree = [0] * (N + 1)
for i in range(N - 1, -1, -1):
	small[i] = query(arr[i] - 1)
	update(arr[i])

ans = 0
for i in range(N):
	ans += big[i] * small[i]
print(ans)
