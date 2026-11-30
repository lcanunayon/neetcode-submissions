"""
UNDERSTAND: Jump from index 0 to end, if possible return true
I: Int array
O: Boolean
E: One array long -> return true

MATCH: Greedy approach

PLAN: Take each index for its jump value, jump as many times as the number shows
Check if it is at the last index when not moving, if it is return True
else False



"""

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        return True if goal == 0 else False