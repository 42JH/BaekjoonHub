import sys

data = sys.stdin.buffer.read().split()
n = int(data[0])
x = 0
for i in range(n):
	a, b = int(data[1 + 2 * i]), int(data[2 + 2 * i])
	x ^= ((a // 3) ^ (b // 3)) * 3 + (a + b) % 3
print('koosaga' if x else 'cubelover')
