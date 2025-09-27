def calculate_span(prices):
    n = len(prices)
    span = [1]*n
    stack = []

    for i in range(n):
        while stack and prices[i] >= prices[stack[-1]]:
            stack.pop()
        span[i] = i+1 if not stack else i-stack[-1]
        stack.append(i)
    return span

prices = [100, 80, 60, 70, 60, 75, 85]
print(calculate_span(prices))  