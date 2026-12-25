# Intuition - > Run the array backwards, target being your last element
# if at any index i, nums[i]+i>=target -> set i as new target
#in the end return if target==0
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums)-1
        for i in range(len(nums)-1,-1,-1):
            if i + nums[i] >= goal:
                goal=i
        return goal==0
            

# Another Solution ->
# At every step we update farthest if i+nums[i] > farthest else we dont, 
# if at any point i>farthest, it means its not possible to to traverse any more 
# else if we reach the end of the array we return True anyways

# Compress a collection of possible states into a single boundary that captures all the information you need.
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for i in range(len(nums)):
            if i>farthest:
                return False
            farthest = max(farthest, i+nums[i])

            if farthest >= len(nums)-1:
                return True
        return True
