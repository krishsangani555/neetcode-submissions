class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        a = {}
        b = {}

        for char in s1:
            a[char] = a.get(char, 0) + 1
        
        # print(a)

        # start_right = len(s1) - 1

        for right in range(len(s2)):
            b[s2[right]] = b.get(s2[right], 0) + 1

            # print("right - left", right - left, "len(s1) - 1", len(s1) - 1)

            if right - left > len(s1) - 1:
                b[s2[left]] -= 1
                left += 1
                
            #     print("removed:", s2[left])

            # print("a:", a)
            # print("b:", b)
            # print("left", left)
            # print("right", right)

            if a.items() <= b.items():
                return True
        
        return False
        

        print(dict(s1_dict))


        