"""
UNDERSTAND: Return length of longest common subsequence if one exists
I: 2 strings
O: Int
E: No subsequence -> return 0
C: text1 and text2 is lowercase, 1 <= text.length, text2.length <= 1000

MATCH: Dynamic programming solution

PLAN: Iterate through each string one by one recursively, compare it to each other if they are the same increment by 1
If they are the same, move the subsequence forward
If it goes out of bounds, return 0

EVAL: O(n *m) time and space
"""

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for j in range(len(text2)+ 1)] for i in range(len(text1) + 1)]

        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i][j+1], dp[i+1][j])
                
        return dp[0][0]