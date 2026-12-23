class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        best = 0
        seen = set()

        for right in range(len(s)):

            # print("seen", seen)
            
            # print("left", s[left], "new right", s[right])

            while s[right] in seen:
                # print("removing", s[left])
                seen.remove(s[left])
                left += 1
                # print("new left", s[left], "right", s[right])

            seen.add(s[right])
            best = max(best, right - left + 1)
            # print(best)

        return best
                


        