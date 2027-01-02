# https://leetcode.com/problems/second-largest-digit-in-a-string/ 

class Solution(object):
	def secondHighest(self, s):
		dig = set(c for c in s if c.isdigit())
		return sorted(dig)[-2] if len(dig) > 1 else -1

class Solution(object):
	def secondHighest(self, s):
		a = -1
		b = -1
		for c in s:
			if c.isdigit():
				n = int(c)
				if n >= a:
					b = a
					a = n
				elif n > b:
					b = n
		return b
