class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        best = 0

        s = list(s)
        
        for right in range(len(s)):
            # print("s:", s)
            if s[left] != s[right]:
                if k>= 1:
                    s[right] = s[left]
                    k -= 1
                    # print("k:", k)

                else:
                    if left <= right:
                        left = right
                    else:
                        return best

            best = max(best, right - left + 1)
            # print("best", best)
        
        
        return best

# solution = Solution()

# print(solution.characterReplacement("AABABBA", 1))




        