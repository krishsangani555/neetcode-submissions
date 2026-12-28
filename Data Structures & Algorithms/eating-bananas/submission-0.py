class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        for i in range(len(piles)):
            left = 1
            right = max(piles)
            result = -1

            def isValid(mid):
                hrs = 0

                for pile in piles:
                    if pile <= mid:
                        hrs += 1
                    elif pile > mid:
                        hrs += math.ceil(pile/mid)
                
                if hrs <= h:
                    return True

                return False

            while left <= right:
                mid = (left + right) // 2
                if isValid(mid):
                    result = mid
                    right = mid - 1
                else:
                    left = mid + 1
            return result




            


        