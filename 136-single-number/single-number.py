class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        for num in nums:
            if freq[num]==1:
                return num
        return -1 
        # result=0
        # for i in nums:
        #     result^=i
        # return result