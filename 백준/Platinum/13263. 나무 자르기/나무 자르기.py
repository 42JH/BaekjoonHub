import sys

data = sys.stdin.buffer.read().split()
n = int(data[0])
a = list(map(int, data[1:n + 1]))
b = list(map(int, data[n + 1:2 * n + 1]))

lines = []
dp = [0] * n

def bad(l1, l2, l3):
	return (l3[1] - l1[1]) * (l1[0] - l2[0]) <= (l2[1] - l1[1]) * (l1[0] - l3[0])

ptr = 0
lines.append((b[0], dp[0]))
for i in range(1, n):
	if ptr >= len(lines):
		ptr = len(lines) - 1
	while ptr + 1 < len(lines) and lines[ptr + 1][0] * a[i] + lines[ptr + 1][1] <= lines[ptr][0] * a[i] + lines[ptr][1]:
		ptr += 1
	dp[i] = lines[ptr][0] * a[i] + lines[ptr][1]
	new = (b[i], dp[i])
	while len(lines) >= 2 and bad(lines[-2], lines[-1], new):
		lines.pop()
	lines.append(new)
print(dp[n - 1])
