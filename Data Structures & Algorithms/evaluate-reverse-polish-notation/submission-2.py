class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        import operator
        stack = []
        operands = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,  
        }

        for x in range(len(tokens)):
            if tokens[x] in operands:
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                temp = operands[tokens[x]](num1,num2)
                stack.append(temp)
            if tokens[x] not in operands:
                stack.append(tokens[x])
        return int(stack[-1])
        