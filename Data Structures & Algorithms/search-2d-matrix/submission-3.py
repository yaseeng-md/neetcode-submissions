class Solution:
    def binary_search(self,list_to_search, target):
        left, right = 0, len(list_to_search) - 1
        # print("List to Search", list_to_search)
        
        while left <= right:
            mid = (left + right) // 2
            if target == list_to_search[mid]:
                return True
            elif list_to_search[mid] > target:
                right = mid - 1
            else:
                
                left = mid + 1
        
        return False
            
        
        
    def searchMatrix(self, matrix: List[List[int]], target: int):
        list_to_search = []
        for ls in matrix:
            if ls[-1] >= target:
                list_to_search = ls
                break
        list_to_search = list(list_to_search)
        return self.binary_search(list_to_search, target)
        # return True if target in list_to_search else False
            
       