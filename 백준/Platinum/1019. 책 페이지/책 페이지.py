n = int(input())
cnt = [0] * 10
point = 1
while point <= n:
	high = n // (point * 10)
	cur = n // point % 10
	low = n % point
	for d in range(10):
		if d < cur:
			cnt[d] += (high + 1) * point
		elif d == cur:
			cnt[d] += high * point + low + 1
		else:
			cnt[d] += high * point
	cnt[0] -= point
	point *= 10
print(*cnt)
