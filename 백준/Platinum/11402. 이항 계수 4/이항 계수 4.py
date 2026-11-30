n, k, m = map(int, input().split())

fact = [1] * m
for i in range(1, m):
	fact[i] = fact[i - 1] * i % m

def comb(a, b):
	if b > a:
		return 0
	return fact[a] * pow(fact[b], m - 2, m) * pow(fact[a - b], m - 2, m) % m

ans = 1
while n or k:
	ans = ans * comb(n % m, k % m) % m
	n //= m
	k //= m
print(ans)
