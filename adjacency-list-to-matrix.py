def adjacency_list_to_matrix(adj_list):
    n = len(adj_list)
    matrix = [[0, 0, 0, 0]]
    matrix = [[0 for col in range(n)] for row in range(n)]
    
    for key, value in adj_list.items():
        for val in value:
            matrix[key][val] = 1
        print(matrix[key])
    return matrix

adj_list = {
    0: [2], 
    1: [2, 3], 
    2: [0, 1, 3], 
    3: [1, 2]
}

adj_list2 = {
    0: [1, 2], 
    1: [2], 
    2: [0, 3], 
    3: [2]
}

adj_list3 = {
    0: [1], 
    1: [0]
}

adj_list4 = {
    0: [], 
    1: [], 
    2: []
}
print(adjacency_list_to_matrix(adj_list))
print(adjacency_list_to_matrix(adj_list2))
print(adjacency_list_to_matrix(adj_list3))
print(adjacency_list_to_matrix(adj_list4))

