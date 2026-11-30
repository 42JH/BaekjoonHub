import sys
input = sys.stdin.readline

n, m = map(int, input().split())
r, c, d = map(int, input().split())
room = [list(map(int, input().split())) for _ in range(n)]

dx = [-1, 0, 1, 0]
dy = [0, 1, 0, -1]
cleaned = [[False] * m for _ in range(n)]
cnt = 0

while True:
	if not cleaned[r][c]:
		cleaned[r][c] = True
		cnt += 1

	found = False
	for i in range(4):
		nr, nc = r + dx[i], c + dy[i]
		if room[nr][nc] == 0 and not cleaned[nr][nc]:
			found = True
			break

	if found:
		d = (d + 3) % 4
		nr, nc = r + dx[d], c + dy[d]
		if room[nr][nc] == 0 and not cleaned[nr][nc]:
			r, c = nr, nc
	else:
		br, bc = r - dx[d], c - dy[d]
		if room[br][bc] == 1:
			break
		r, c = br, bc

print(cnt)
