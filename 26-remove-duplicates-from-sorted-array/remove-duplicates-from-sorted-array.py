class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return 1
        i = 0
        j= i+1
        k = 1
        while j<n:
            if nums[j]==nums[j-1]:
                j+=1
            else:
                nums[i+1]=nums[j] 
                i+=1
                k+=1
                j+=1  
        return k