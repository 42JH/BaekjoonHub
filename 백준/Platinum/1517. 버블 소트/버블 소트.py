import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
tmp = [0] * n
ans = 0

def merge_sort(lo, hi):
	global ans
	if hi - lo <= 1:
		return
	mid = (lo + hi) // 2
	merge_sort(lo, mid)
	merge_sort(mid, hi)
	i, j, k = lo, mid, lo
	while i < mid and j < hi:
		if a[i] <= a[j]:
			tmp[k] = a[i]
			i += 1
		else:
			tmp[k] = a[j]
			ans += mid - i
			j += 1
		k += 1
	while i < mid:
		tmp[k] = a[i]
		i += 1
		k += 1
	while j < hi:
		tmp[k] = a[j]
		j += 1
		k += 1
	a[lo:hi] = tmp[lo:hi]

merge_sort(0, n)
print(ans)
