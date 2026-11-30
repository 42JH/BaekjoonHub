import sys

data = sys.stdin.buffer.read().split()

def node(x):
	if x > 0:
		return 2 * (x - 1)
	return 2 * (-x - 1) + 1

def solve(n, clauses):
	V = 2 * n
	graph = [[] for _ in range(V)]
	rev = [[] for _ in range(V)]
	for x, y in clauses:
		a, b = node(x), node(y)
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
	return all(comp[2 * i] != comp[2 * i + 1] for i in range(n))

idx = 0
out = []
while idx < len(data):
	n, m = int(data[idx]), int(data[idx + 1])
	idx += 2
	clauses = [(1, 1)]
	for _ in range(m):
		clauses.append((int(data[idx]), int(data[idx + 1])))
		idx += 2
	out.append('yes' if solve(n, clauses) else 'no')
print('\n'.join(out))
