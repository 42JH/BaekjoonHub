import sys
input = sys.stdin.readline

while True:
	line = input()
	if not line.strip():
		break
	n = int(line)
	words = [input().strip() for _ in range(n)]

	trie = {}
	for word in words:
		node = trie
		for ch in word:
			if ch not in node:
				node[ch] = {}
			node = node[ch]
		node['*'] = True

	total = 0
	for word in words:
		node = trie[word[0]]
		cnt = 1
		for ch in word[1:]:
			if len(node) > 1:
				cnt += 1
			node = node[ch]
		total += cnt
	print('%.2f' % (total / n))
