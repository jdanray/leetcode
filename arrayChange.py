# https://leetcode.com/problems/replace-elements-in-an-array/

class Solution(object):
	def arrayChange(self, nums, operations):
		val = collections.defaultdict(int)
		idx = collections.defaultdict(int)
		for i, n in enumerate(nums):
			idx[n] = i
			val[i] = n

		for (cur, new) in operations:
			i = idx[cur]
			val[i] = new
			idx[new] = i

		return [val[i] for i in range(len(nums))]

class Solution(object):
	def arrayChange(self, nums, operations):
		idx = collections.defaultdict(int)
		for i, n in enumerate(nums):
			idx[n] = i

		for a, b in operations:
			idx[b] = idx[a]
			idx[a] = -1

		res = [-1 for _ in range(len(nums))]
		for n, i in idx.items():
			if i != -1:
				res[i] = n

		return res
