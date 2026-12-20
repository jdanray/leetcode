# https://leetcode.com/problems/sum-of-subarray-extremum-ratios-i/ 

class Solution(object):
	def extremumRatioSum(self, nums):
		N = len(nums)
		res = 0
		for i in range(N):
			mx = nums[i]
			mn = nums[i]
			for j in range(i, N):
				mx = max(mx, nums[j])
				mn = min(mn, nums[j])
				res += 1.0 * mx / mn
		return res
