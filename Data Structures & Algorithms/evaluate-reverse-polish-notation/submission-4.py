class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        numbers = []

        for token in tokens:
            if not token in {"+", "-", "/", "*"}:
                numbers.append(int(token))
            else:

                operator = token

                num2 = numbers.pop()
                num1 = numbers.pop()

                # print("num1", num1)
                # print("num2", num2)

                if operator == "+":
                    numbers.append(num1 + num2)
                    # print(num1, "+", num2)
                elif operator == "*":
                    numbers.append(num1 * num2)
                    # print(num1, "*", num2)
                elif operator == "-":
                    numbers.append(num1 - num2)
                    # print(num1, "-", num2)
                elif operator == "/":
                    numbers.append(int(num1 / num2))
                    # print(num1, "/", num2)

        return numbers.pop()





        