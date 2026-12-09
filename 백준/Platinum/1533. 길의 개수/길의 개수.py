import sys
input = sys.stdin.readline
MOD = 1000003

def mul(a, b):
	size = len(a)
	c = [[0] * size for _ in range(size)]
	for i in range(size):
		for k in range(size):
			if a[i][k] == 0:
				continue
			for j in range(size):
				c[i][j] += a[i][k] * b[k][j]
		for j in range(size):
			c[i][j] %= MOD
	return c

n, s, e, t = map(int, input().split())
size = n * 5
mat = [[0] * size for _ in range(size)]
for i in range(n):
	for k in range(1, 5):
		mat[i * 5 + k][i * 5 + k - 1] = 1
for i in range(n):
	row = input().strip()
	for j in range(n):
		w = int(row[j])
		if w > 0:
			mat[i * 5][j * 5 + w - 1] = 1

result = [[0] * size for _ in range(size)]
for i in range(size):
	result[i][i] = 1
while t > 0:
	if t % 2 == 1:
		result = mul(result, mat)
	mat = mul(mat, mat)
	t //= 2
print(result[(s - 1) * 5][(e - 1) * 5])
