import sys

data = sys.stdin.buffer.read().split()
n = int(data[0])
stack = []
ans = 0
for i in range(1, n + 1):
	h = int(data[i])
	same = 1
	while stack and stack[-1][0] <= h:
		top, cnt = stack.pop()
		ans += cnt
		if top == h:
			same += cnt
	if stack:
		ans += 1
	stack.append((h, same))
print(ans)
