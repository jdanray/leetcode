# https://leetcode.com/problems/assign-umbrella-on-rainy-days/ 

class Solution(object):
	def assignUmbrella(self, rain):
		a = 0
		b = 0
		res = []
		for i, r in enumerate(rain):
			if r == 0:
				res.append("None")
			elif a <= b and i + 1 < len(rain) and rain[i + 1] == 1:
				a += 1
				res.append("Alice")
			else:
				b += 1
				res.append("Bob")

		return res
