class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        dup={}
        for i,num in enumerate(nums):
            if num in dup:
                if i-dup[num]<=k:
                    return True
            dup[num]=i
        return False