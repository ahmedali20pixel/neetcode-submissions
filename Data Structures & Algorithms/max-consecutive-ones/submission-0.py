class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        out = 0
        streak = 0
        for i in range(0,len(nums)):
            if nums[i] == 1:
                out += 1
            else:
                if out > streak:
                    streak = out
                out = 0
        return max(streak, out)