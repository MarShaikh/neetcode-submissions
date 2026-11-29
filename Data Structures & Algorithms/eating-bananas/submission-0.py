class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r # result k will be at most the max(piles)

        while l <= r:
            k = (l + r) // 2 
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
            
            if hours <= h:
                res = k
                r = k - 1 # check if even a lower value exists
            else:
                l = k + 1 # check if k can be found on the other side
        
        return res