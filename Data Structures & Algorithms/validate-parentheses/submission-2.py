class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in range(len(s)):
            if (s[i] == '(' or s[i] == '{' or s[i] == '['):
                stack.append(s[i])
            elif len(stack) > 0:
                if s[i] == ')':
                    if stack[-1] == '(':
                        stack.pop()
                    else:
                        return False                      
                elif s[i] == '}':
                    if stack[-1] == '{':
                        stack.pop()
                    else:
                        return False
                elif s[i] == ']':
                    if stack[-1] == '[':
                        print("W")
                        stack.pop()
                    else:
                        print("W")
                        return False
            else:
                return False
        print(stack)
        if len(stack) != 0:
            return False
        else:
            return True


