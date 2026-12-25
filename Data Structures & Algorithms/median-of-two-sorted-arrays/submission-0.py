import math
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def merge(left, right):
            res = []
            i = j = 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    res.append(left[i])
                    i += 1
                else:
                    res.append(right[j])
                    j += 1

            
            res.extend(left[i:])
            res.extend(right[j:])
            return res

        res = merge(nums1, nums2)
        # print(res)
        # Odd
        if len(res) % 2 != 0: 
            # print("Odd number", len(res)%2)
            mid = (len(res)-1) // 2 
            return res[mid]
        else:
            print("Even number", len(res)%2)
            div = int(len(res) / 2)
            # print("Floor, Ceil",div, div-1)
            return (res[div] + res[div-1]) / 2




        
