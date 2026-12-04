# https://leetcode.com/problems/minimum-range-after-sum-operations/ 

"""
Sort the arguments, so that A <= B <= C.

The range R is the difference between the max and the min. So, R = C - A. The problem is to minimize R.

Now, prima facie, we can decrease R by either increasing A or decreasing C.

In fact, we can't decrease R by increasing A. For we increase A by replacing it with B + C, with B becoming the new min. So, now R = (B + C) - B = C. Before, R was equal to C - A. Because A >= 1, C - A < C. So, increasing A actually increases R.

That means that we can only decrease R by decreasing C. We decrease C iff we replace C with A + B, and A + B < C. 

It is impossible to decrease C with another replacement operation. For C can only be replaced with A + B, so to decrease C, we would need to decrease A or B, and it's impossible to decrease either. A cannot be decreased because A <= B <= C, which means that B + C > A. Likewise, A + C > B. Therefore, B is minimized after one operation. Therefore, R is minimized.
"""

class Solution(object):
	def minRange(self, a, b, c):
		a, b, c = sorted([a, b, c])
		return min(c, a + b) - a
