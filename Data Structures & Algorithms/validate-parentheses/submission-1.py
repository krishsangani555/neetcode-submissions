class Solution:
    def isValid(self, s: str) -> bool:
        #check if it's match is the last one in seen if it is pop it if not then return false

        stack = []
        matches = {"]": "[", ")": "(", "}": "{"}

        for i in range(len(s)):
            if s[i] in matches:
                if stack and stack[-1] == matches[s[i]]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(s[i])

        return len(stack) == 0