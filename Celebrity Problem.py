def find_celebrity(matrix, n):
    stack = list(range(n))
    
    while len(stack) > 1:
        a = stack.pop()
        b = stack.pop()
        if matrix[a][b] == 1:
            stack.append(b)
        else:
            stack.append(a)
    
    celeb = stack.pop()
    if all(matrix[celeb][i] == 0 for i in range(n) if i != celeb) and \
       all(matrix[i][celeb] == 1 for i in range(n) if i != celeb):
        return celeb
    return -1

matrix = [[0,1,0],
          [0,0,0],
          [0,1,0]]
print(find_celebrity(matrix, 3))  