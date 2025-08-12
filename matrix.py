# Define two matrices
matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matrix2 = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
def add(m1, m2):
    return [[m1[i][j] + m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1))]
def transpose(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]
def multiply(m1, m2):
    result = [[0 for _ in range(len(m2[0]))] for _ in range(len(m1))]
    for i in range(len(m1)):
        for j in range(len(m2[0])):
            for k in range(len(m2)):
                result[i][j] += m1[i][k] * m2[k][j]
    return result
added_matrix= add(matrix1, matrix2)
transposed_matrix1 = transpose(matrix1)
multiplied_matrix= multiply(matrix1, matrix2)

print("Matrix 1:")
for m1 in matrix1:
    print(m1)

print("Matrix 2:")
for m2 in matrix2:
    print(m2)

print("Added Matrix:")
for i in added_matrix:
    print(i)

print("Transposed Matrix 1:")
for j in transposed_matrix1:
    print(j)

print("Multiplied Matrix:")
for k in multiplied_matrix:
    print(k)
