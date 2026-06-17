class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        fcount=0 
        count=0
        if 1 <= len(nums) <= 100000:
            for item in nums:
                if item ==1:
                    count+=1
                    if fcount<count: fcount=count
                else:
                       count=0
            print(f"count is: {fcount}")
            return fcount
