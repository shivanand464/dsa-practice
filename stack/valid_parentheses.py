def is_valid(s):
    pairs = {")": "(", "]":"[","}":"{"}
    stack = []

    for ch in s:
        if ch in pairs:
            if len(stack) == 0 or stack[-1] != pairs[ch]:
                return False
            else:
                stack.pop()
        else:
            stack.append(ch)
    return len(stack) == 0

print(is_valid("()[]{}"))   # True
print(is_valid("([)]"))     # False
print(is_valid("{[]}"))     # True
print(is_valid("("))        # False
print(is_valid(")"))        # False

print(is_valid("()"))

def valid_parentheses(s):
    pairs = {
        ")":"(", "]":"[","}":"{"
    }
    stack = []

    for ch in s:
        if ch in pairs:
            if len(stack)==0 or stack[-1]!=pairs[ch]:
                return False
            else:
                stack.pop()
        else:
            stack.append(ch)
    return len(stack)==0