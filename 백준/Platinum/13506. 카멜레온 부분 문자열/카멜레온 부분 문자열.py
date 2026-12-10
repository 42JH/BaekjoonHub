import sys
input = sys.stdin.readline

s = input().strip()
n = len(s)
pi = [0] * n
j = 0
for i in range(1, n):
	while j > 0 and s[i] != s[j]:
		j = pi[j - 1]
	if s[i] == s[j]:
		j += 1
	pi[i] = j

k = pi[n - 1]
found = False
for i in range(n - 1):
	if pi[i] == k:
		found = True
		break

if k == 0:
	print(-1)
elif found:
	print(s[:k])
elif pi[k - 1] > 0:
	print(s[:pi[k - 1]])
else:
	print(-1)
