# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/ 

class Solution(object):
	def maxProduct(self, nums):
		MIN = -10 ** 5
		MAX = 10 ** 5
		indexes = [[0, 1], [0, -1], [-1, -2]]

		nums = sorted(nums)
		res = float('-inf')
		for (i, j) in indexes:
			p = nums[i] * nums[j]

			if p < 0:
				p *= MIN
			else:
				p *= MAX

			res = max(res, p)

		return res
