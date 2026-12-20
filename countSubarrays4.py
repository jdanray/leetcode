# https://leetcode.com/problems/count-subarrays-with-exactly-two-equal-endpoints/ 

class Solution(object):
	def countSubarrays(self, nums):
		seen = collections.defaultdict(bool)
		res = 0
		for n in nums:
			if seen[n]:
				res += 1
			else:
				seen[n] = True
		return res
