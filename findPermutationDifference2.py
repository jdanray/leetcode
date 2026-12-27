# https://leetcode.com/problems/permutation-difference-between-two-strings-ii/ 

class Solution(object):
	def findPermutationDifference(self, s, t):
		sidx = collections.defaultdict(list)
		tidx = collections.defaultdict(list)
		for i in range(len(s)):
			sidx[s[i]].append(i)
			tidx[t[i]].append(i)

		res = 0
		for c in sidx:
			for i in range(len(sidx[c])):
				res += abs(sidx[c][i] - tidx[c][i])

		return res
