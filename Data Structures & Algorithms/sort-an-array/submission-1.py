class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def mergesort(arr): 

            if len(arr) < 2: 
                return arr
            
            m = len(arr)//2
            left = mergesort(arr[:m])
            right = mergesort(arr[m:])

            i = 0
            j = 0
            k = 0
            while i < len(left) and j < len(right): 

                if left[i] < right[j]: 
                    arr[k] = left[i]
                    i+=1
                    k+=1
                else: 
                    arr[k] = right[j]
                    j+=1
                    k+=1
            
            while i<len(left): 
                arr[k] = left[i]
                i+=1
                k+=1
            while j<len(right): 
                arr[k] = right[j]
                j+=1
                k+=1

            return arr
            
        return mergesort(nums)
        