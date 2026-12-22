from math import ceil
class Solution:
    def check(self, piles, h, min_ele):
        number_of_piles = [ceil(i / min_ele) for i in piles]
        sum_of_piles = sum(number_of_piles)
        if sum_of_piles <= h:
            return True
        else:
            return False
        
        

    def minEatingSpeed(self, piles: List[int], h: int):
        upper_bound =  max(piles)
        min_ele = float("inf")
        self.check(piles, min_ele=2, h = 4)
        
        left, right = 1, upper_bound
        
        while left <= right:
            
            mid = (left + right) // 2
            
            if self.check(piles, h, mid):
                min_ele = min(min_ele, mid)
                right = mid - 1
            else:
                left = mid + 1
        
        return min_ele