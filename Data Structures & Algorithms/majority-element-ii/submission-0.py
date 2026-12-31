class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n=len(nums)//3
        count={}
        result=set()
        for num in nums:
            count[num]=count.get(num,0)+1
        
        for num in nums:
            if count[num]>n:
                result.add(num)
        return list(result)