# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/ 

class Solution(object):
	def minLights(self, lights):
		N = len(lights)

		# 1. Create intervals for all roads lit

		lit = []
		for i, l in enumerate(lights):
			if l != 0:
				s = max(0, i - l)
				f = min(N - 1, i + l)
				lit.append([s, f])

		if not lit:
			return (N // 3) + (not not N % 3)

		# 2. Merge intervals

		lit = sorted(lit, key=lambda l: l[0])
		cov = [lit[0]]
		for i in range(1, len(lit)):
			if lit[i][0] <= cov[-1][1]:
				cov[-1][1] = max(cov[-1][1], lit[i][1])
			else:
				cov.append(lit[i])

		# 3. Place lights in the middle of each unlit stretch of road
		# This minimizes the number of lights needed

		f = 0
		res = 0
		for (a, b) in cov:
			if a > f:
				res += (a - f) // 3
				res += not not (a - f) % 3
			f = b + 1

		res += (N - f) // 3
		res += not not (N - f) % 3

		return res
