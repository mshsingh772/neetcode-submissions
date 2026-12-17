class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        while val in nums:
            nums.pop(int(nums.index(val)))
        return len(nums)