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
                    return best

            best = right - left + 1
            # print("best", best)
        
        
        return best





        