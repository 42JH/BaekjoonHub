import sys
from itertools import accumulate

data = sys.stdin.buffer.read().split()
n, l = int(data[0]), int(data[1])
out = sys.stdout

if l >= 32:
	prev_suf = None
	for start in range(0, n, l):
		block = list(map(int, data[2 + start:2 + min(start + l, n)]))
		pre = list(accumulate(block, min))
		if prev_suf is None:
			res = pre
		else:
			res = list(map(min, prev_suf[1:], pre))
			if len(block) == l:
				res.append(pre[-1])
		if start:
			out.write(' ')
		out.write(' '.join(map(str, res)))
		prev_suf = list(accumulate(reversed(block), min))[::-1]
else:
	j = l.bit_length() - 1
	d = l - (1 << j)
	CHUNK = 1 << 16
	for start in range(0, n, CHUNK):
		lo = max(0, start - (l - 1))
		seg = list(map(int, data[2 + lo:2 + min(start + CHUNK, n)]))
		m = seg
		for k in range(j):
			h = 1 << k
			m = m[:h] + list(map(min, m[h:], m[:-h]))
		if d:
			m = m[:d] + list(map(min, m[d:], m[:-d]))
		if start:
			out.write(' ')
		out.write(' '.join(map(str, m[start - lo:])))
out.write('\n')
