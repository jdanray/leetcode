# https://leetcode.com/problems/first-matching-character-from-both-ends/ 

class Solution(object):
	def firstMatchingIndex(self, s):
		i = 0
		j = len(s) - 1
		while i <= j and s[i] != s[j]:
			i += 1
			j -= 1
            
		return i if s[i] == s[j] else -1
