from math import ceil
class Solution:
    def check(self, piles, h, min_ele):
        total_hours = sum(ceil(pile / min_ele) for pile in piles)
        return total_hours <= h
        
        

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