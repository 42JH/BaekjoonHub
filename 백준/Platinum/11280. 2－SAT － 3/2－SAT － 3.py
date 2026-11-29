import sys

data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
V = 2 * n
graph = [[] for _ in range(V)]
rev = [[] for _ in range(V)]

def node(x):
	if x > 0:
		return 2 * (x - 1)
	return 2 * (-x - 1) + 1

for i in range(m):
	a, b = node(int(data[2 + 2 * i])), node(int(data[3 + 2 * i]))
	graph[a ^ 1].append(b)
	graph[b ^ 1].append(a)
	rev[b].append(a ^ 1)
	rev[a].append(b ^ 1)

visited = [False] * V
order = []
for s in range(V):
	if visited[s]:
		continue
	visited[s] = True
	stack = [s]
	its = [iter(graph[s])]
	while its:
		for y in its[-1]:
			if not visited[y]:
				visited[y] = True
				stack.append(y)
				its.append(iter(graph[y]))
				break
		else:
			its.pop()
			order.append(stack.pop())

comp = [-1] * V
cnt = 0
for s in reversed(order):
	if comp[s] != -1:
		continue
	comp[s] = cnt
	stack = [s]
	while stack:
		x = stack.pop()
		for y in rev[x]:
			if comp[y] == -1:
				comp[y] = cnt
				stack.append(y)
	cnt += 1

ok = all(comp[2 * i] != comp[2 * i + 1] for i in range(n))
print(1 if ok else 0)
