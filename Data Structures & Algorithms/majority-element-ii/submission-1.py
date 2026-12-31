class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n=len(nums)//3
        count={}
        result=[]
        for num in nums:
            count[num]=count.get(num,0)+1
        
        for key,value in count.items():
            if value>n:
                result.append(key)
        return list(result)