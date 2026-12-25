def transpose(matrix: list):
    new_matrix = []
    count = 0
    mcount = 0
    for t in range(len(matrix)):
        new_matrix.append([])
    


    for item in matrix:
        for i in item:
            new_matrix[count].append(i)
            count += 1
        if count == len(matrix):
            count = 0
    
    
    
    
    for item in new_matrix:
        matrix[mcount] = new_matrix[mcount]
        mcount += 1

    print(matrix)




if __name__ == "__main__":

    matrix = [[1, 2], [1, 2]]
    
    transpose(matrix)