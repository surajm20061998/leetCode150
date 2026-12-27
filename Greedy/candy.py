# TLEd Solution 
class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        arr = [1]*n

        for i in range(n-1):
            if ratings[i] == ratings[i+1]:
                continue
            if ratings[i+1] > ratings[i]:
                arr[i+1] = arr[i]+1
            elif arr[i] == arr[i+1]:
                arr[i+1] = arr[i]
                arr[i]+=1
                for j in range(i-1,-1,-1):
                    if ratings[j]>ratings[j+1]:
                        if arr[j+1] < arr[j]:
                            break
                        arr[j]+=1
        return sum(arr)
        


# Two Pass Solution        
# Initialize an array where each child starts with 1 candy.
# First pass (left to right): if a child's rating is higher than their left neighbor's, set their candy count to one more than the left neighbor.
# Second pass (right to left): if a child's rating is higher than their right neighbor's, set their candy count to the maximum of its current value and one more than the right neighbor.
# Return the sum of all candies.

class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        arr = [1]*n

        for i in range(1,n):
            if ratings[i-1]<ratings[i]:
                arr[i] = arr[i-1]+1
        
        for i in range(n-2,-1,-1):
            if ratings[i] > ratings[i+1]:
                arr[i] = max(arr[i], arr[i+1]+1)
        return sum(arr)
        