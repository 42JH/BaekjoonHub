import sys
input = sys.stdin.readline

n = int(input())
h = [int(input()) for _ in range(n)]
h.append(0)

stack = []
ans = 0
for i in range(n + 1):
	while stack and h[stack[-1]] > h[i]:
		height = h[stack.pop()]
		if stack:
			width = i - stack[-1] - 1
		else:
			width = i
		ans = max(ans, height * width)
	stack.append(i)
print(ans)
