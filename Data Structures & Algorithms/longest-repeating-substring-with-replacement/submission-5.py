class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        best = 0
        count = {}

        s = list(s)
        
        for right in range(len(s)):

            #frequency of each letter
        
            count[s[right]] = count.get(s[right], 0) + 1
            max_letter_count = max(count.values())
            # print("count", count)
            # print("max_letter_count", max_letter_count)

            #while the window - max letter count is greater than k
            #increase left side of window

            while right - left + 1 - max_letter_count > k:
                count[s[left]] -= 1
                left += 1
                # print("new count", count)
            
            # print("Left:", left, "Right:", right)




            best = max(best, right - left + 1)
            # print("best", best)
        
        
        return best

# solution = Solution()

# print(solution.characterReplacement("ABBB", 1))




        