class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_freq=[]
        freq={}
        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for key,value in freq.items():
                k_freq.append([value,key])
        k_freq.sort(reverse=True)
        result=[]
        for i in range(k):
            result.append(k_freq[i][1])
        return result
            

