# https://leetcode.com/problems/maximum-reachable-level/ 

class Solution(object):
	def maxLevel(self, x, fastRate, slowRate, t):
		while x < 100:
			if x < 70:
				if fastRate > t:
					return x
				else:
					t -= fastRate
			elif x >= 70:
				if slowRate > t:
					return x
				else:
					t -= slowRate
			x += 1
		return x
