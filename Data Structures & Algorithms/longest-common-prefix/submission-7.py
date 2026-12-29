class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        prefix=strs[0]
        right=len(prefix)
        left=0
        while left < right:
            for text in strs[1:]:
                if left>=len(text) or text[left]!=prefix[left]:
                    return prefix[:left]
            left+=1
        return prefix
