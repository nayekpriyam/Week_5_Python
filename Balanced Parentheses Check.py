def is_balanced(expression):
    stack = []
    mapping = {')':'(', '}':'{', ']':'['}

    for char in expression:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping.keys():
            if stack == [] or mapping[char] != stack.pop():
                return False
    return stack == []

print(is_balanced("{[()]}"))  
print(is_balanced("{[(])}")) 