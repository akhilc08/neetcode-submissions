class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        if triplets[0] == target: return True

        for j in range(1, len(triplets)): 
            i = j-1
            ti = triplets[i]
            tj = triplets[j]
            
          
            if ti[0] > target[0] or ti[1] > target[1] or ti[2] > target[2]: continue
            if tj[0] > target[0] or tj[1] > target[1] or tj[2] > target[2]: 
                triplets[j] = ti
                continue
            triplets[j] = [max(ti[0], tj[0]), max(ti[1], tj[1]), max(ti[2], tj[2])]
            if triplets[j] == target: return True 

            print(triplets[j], triplets[i])
        return False