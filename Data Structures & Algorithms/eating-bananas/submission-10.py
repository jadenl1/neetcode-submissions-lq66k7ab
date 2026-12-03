class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = float('inf')

        l = 1
        r = max(piles)

        while l <= r:
            print('....')
            curr_k = (l + r) // 2

            # try this k
            curr_sum = 0
            for pile in piles:
                curr_sum += math.ceil(pile / curr_k)
            
            if curr_sum <= h:
                k = min(k, curr_k)  # valid k
                r = curr_k - 1 # try slowing down more
            elif curr_sum > h:
                l = curr_k + 1 # too slow, speed up
        
        return k

