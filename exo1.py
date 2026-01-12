



def echange(A,i,j):
    for k in range(len(A[0])):
        tmp=A[i][k]
        A[i][k]=A[j][k]
        A[j][k]=tmp

A=[[1,2,3],[4,5,6],[7,8,9]]
echange(A,0,2)
print(A)

print("=====================================================")
for row in A:
    print(row)