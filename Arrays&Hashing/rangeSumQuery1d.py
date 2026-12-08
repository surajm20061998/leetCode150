class NumArray:

    def __init__(self, nums: list[int]):
        self.sumarray = []
        self.sumarray.append(nums[0])
        for i in range(1, len(nums)):
            self.sumarray.append(self.sumarray[i-1]+nums[i])
        
    def sumRange(self, left: int, right: int) -> int:
        if left==0:
            return self.sumarray[right]
        else:
            return self.sumarray[righ] - self.sumarray[left]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)