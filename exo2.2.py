def transvection(A,k,i,alpha):
    for j in range(len(A[0])):
        A[k][j]=A[k][j]-(alpha*A[i][j])

A=[[10,20,30],
   [1,2,3],
   [5,5,5]]
transvection(A,0,1,2)
print(A)
print("=====================================================")
for row in A:
    print(row)