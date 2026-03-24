matrix = []

print("enter matrix::")

for i in range(3):
    row = []
    for j in range(3):
        num = int(input())
        row.append(num)
    matrix.append(row)

print("\n matrix with row sum")

for i in range(3):
    row_sum = sum(matrix[i])
    print(matrix[i], "row sum =", row_sum)

print("\n column sum:")
for j in range(3):
    col_sum = 0
    for i in range(3):
        col_sum += matrix[i][j]
    print("column", j+1, "sum =", col_sum)