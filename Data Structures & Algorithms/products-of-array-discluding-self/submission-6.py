class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        seen = set()

        product = 1
        output = []
        has_0 = False
        has_non_0 = False

        for num in nums:
            if num == 0:
                has_0 = True
                print("has 0")
                product = 0
            else:
                has_non_0 = True
                product *= num
            
            seen.add(num)

            
        
        for num in nums:
            seen.remove(num)
            if 0 in seen:
                output.append(0)
                seen.add(num)
            elif has_0 and num != 0:
                output.append(0)
            elif has_0 and num == 0:
                output.append(product)
            else:
                output.append(product//num)

        return output


        