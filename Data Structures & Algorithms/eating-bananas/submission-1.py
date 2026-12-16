class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l , r = 1 , max(piles)
        res = []

        while l <= r:
            mid = (r + l) // 2
            hours = 0
            for pile in piles:
                hours += math.ceil(float(pile) / mid)
            
            if hours <= h:
                res.append(mid)
                r = mid - 1
            else:
                l = mid + 1
        return min(res)
