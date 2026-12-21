import sys
input = sys.stdin.readline

def make_table(pattern):
	table = [0] * K
	j = 0
	for i in range(1, K):
		while j > 0 and pattern[i] != pattern[j]:
			j = table[j - 1]
		if pattern[i] == pattern[j]:
			j += 1
			table[i] = j
	return table

def kmp(text, pattern, table):
	j = 0
	for i in range(len(text)):
		while j > 0 and text[i] != pattern[j]:
			j = table[j - 1]
		if text[i] == pattern[j]:
			j += 1
			if j == K:
				return True
	return False

N, K = map(int, input().split())
codes = []
for _ in range(N):
	M = int(input())
	codes.append(list(map(int, input().split())))

ans = 'NO'
for s in range(len(codes[0]) - K + 1):
	pattern = codes[0][s:s + K]
	table = make_table(pattern)
	flag = True
	for i in range(1, N):
		if not kmp(codes[i], pattern, table) and not kmp(codes[i][::-1], pattern, table):
			flag = False
			break
	if flag:
		ans = 'YES'
		break

print(ans)
