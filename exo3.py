def echange(A,i,j):
    for k in range(len(A[0])):
        tmp=A[i][k]
        A[i][k]=A[j][k]
        A[j][k]=tmp

def transvection(A,k,i,alpha):
    for j in range(len(A[0])):
        A[k][j]=A[k][j]-(alpha*A[i][j])

def determinant(A):
    n=len(A)
    d=1
    for i in range(n):
        if A[i][i]==0:
            for k in range(i+1,n):
                if A[k][i]!=0:
                    echange(A,i,k)
                    d=d*-1
                    break
        if A[i][i]==0:
            return 0
        for k in range(i+1,n):
            x=A[k][i]/A[i][i]
            transvection(A,k,i,x)
    for i in range(n):
        d=d*A[i][i]
    return d

m=[[2,1,1],[1,2,1],[1,1,2]]

print("déterminant d’une matrice par la méthode du pivot de Gauss-Jordan")
print("="*8)
print(determinant(m))