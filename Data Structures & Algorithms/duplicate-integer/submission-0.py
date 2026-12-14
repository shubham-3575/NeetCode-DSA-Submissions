class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ms = set()
        for val in nums:
            if val in ms:
                return True
            ms.add(val)
        return False

                
        