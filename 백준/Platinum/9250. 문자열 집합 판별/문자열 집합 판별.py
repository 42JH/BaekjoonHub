import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
go = [[0] * 26]
end = [False]
for _ in range(n):
	cur = 0
	for ch in input().strip():
		c = ord(ch) - 97
		if go[cur][c] == 0:
			go[cur][c] = len(go)
			go.append([0] * 26)
			end.append(False)
		cur = go[cur][c]
	end[cur] = True

fail = [0] * len(go)
q = deque()
for c in range(26):
	if go[0][c]:
		q.append(go[0][c])
while q:
	x = q.popleft()
	end[x] = end[x] or end[fail[x]]
	for c in range(26):
		y = go[x][c]
		if y:
			fail[y] = go[fail[x]][c]
			q.append(y)
		else:
			go[x][c] = go[fail[x]][c]

out = []
for _ in range(int(input())):
	cur = 0
	found = False
	for ch in input().strip():
		cur = go[cur][ord(ch) - 97]
		if end[cur]:
			found = True
			break
	out.append('YES' if found else 'NO')
print('\n'.join(out))
