class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        best = 0

        # start with left at 0 and right at 0
        # increase right by one every loop
        # set left to best small
        # if left + 1 is smaller than previous small then make it best small
        

        for right in range(1, len(prices)):

            if prices[right] < prices[left]:
                left = right

            best = max(prices[right] - prices[left], best)

        return best
            



            
        