def dfs(adj_matrix, start_node):
    visited = []
    stack = [start_node]

    while stack:
        current = stack.pop()
        if current not in visited:
            visited.append(current)
            neighbors = adj_matrix[current]
            for node in range(len(neighbors)):
                if adj_matrix[current][node] == 1:
                    stack.append(node)

    return visited

matrix1 = [
    [0, 1, 0, 0], 
    [1, 0, 1, 0], 
    [0, 1, 0, 1], 
    [0, 0, 1, 0]
]
node_label1 = 1 

matrix2 = [
    [0, 1, 0, 0], 
    [1, 0, 1, 0], 
    [0, 1, 0, 1], 
    [0, 0, 1, 0]
]
node_label2 = 3 

matrix3 = [
    [0, 1, 0, 0], 
    [1, 0, 1, 0], 
    [0, 1, 0, 0], 
    [0, 0, 0, 0]
]
node_label3 = 3 

matrix4 = [
    [0, 1, 0, 0], 
    [1, 0, 0, 0], 
    [0, 0, 0, 1], 
    [0, 0, 1, 0]
]
node_label4 = 3 

matrix5 = [
    [0, 1, 0, 0], 
    [1, 0, 0, 0], 
    [0, 0, 0, 1], 
    [0, 0, 1, 0]
]
node_label5 = 0 

#print(dfs(matrix1, node_label1)) # 1, 2, 3, 0
#print(dfs(matrix2, node_label2)) # 3, 2, 1, 0
#print(dfs(matrix3, node_label3)) # 3
#print(dfs(matrix4, node_label4)) # 3, 2
#print(dfs(matrix5, node_label5)) # 0, 1

