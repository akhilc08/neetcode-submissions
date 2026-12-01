class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        hand.sort()
        hmap = defaultdict(int)

        for num in hand: 
            hmap[num] += 1

        for num in hand: 
            if hmap[num]: 

                for i in range(num, num+groupSize): 
                    if not hmap[i]: return False
                    hmap[i] -=1
        
        return True


        