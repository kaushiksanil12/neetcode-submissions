class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen =set(nums)
        longest=0
        for num in nums:
            if num-1 not in seen:
                current=num
                count=1
                while current+1 in seen:
                    current+=1
                    count+=1
                longest=max(count,longest)
        return longest
                

