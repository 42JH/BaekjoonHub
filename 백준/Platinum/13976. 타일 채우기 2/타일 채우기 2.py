MOD = 1000000007

def mul(a, b):
	return [[(a[0][0] * b[0][0] + a[0][1] * b[1][0]) % MOD, (a[0][0] * b[0][1] + a[0][1] * b[1][1]) % MOD],
			[(a[1][0] * b[0][0] + a[1][1] * b[1][0]) % MOD, (a[1][0] * b[0][1] + a[1][1] * b[1][1]) % MOD]]

def power(m, e):
	res = [[1, 0], [0, 1]]
	while e:
		if e & 1:
			res = mul(res, m)
		m = mul(m, m)
		e >>= 1
	return res

n = int(input())
if n % 2:
	print(0)
else:
	k = n // 2
	if k == 1:
		print(3)
	else:
		p = power([[4, MOD - 1], [1, 0]], k - 1)
		print((p[0][0] * 3 + p[0][1] * 1) % MOD)
