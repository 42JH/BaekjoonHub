n = int(input())
x = 0
for p in map(int, input().split()):
	x ^= p
print('koosaga' if x else 'cubelover')
