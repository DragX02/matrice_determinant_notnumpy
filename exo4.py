def echange(A,i,j):
    for k in range(len(A[0])):
        tmp=A[i][k]
        A[i][k]=A[j][k]
        A[j][k]=tmp

def transvection(A,k,i,alpha):
    for j in range(len(A[0])):
        A[k][j]=A[k][j]-(alpha*A[i][j])

def inverse_gauss_jordan(A):
    n=len(A)
    m=len(A[0])
    
    for i in range(n):
        for j in range(n):
            if i==j:
                A[i].append(1)
            else:
                A[i].append(0)
    
    r=0
    for j in range(n):
        max_val=abs(A[r][j])
        k=r
        for x in range(r+1,n):
            if abs(A[x][j])>max_val:
                max_val=abs(A[x][j])
                k=x
        
        if A[k][j]!=0:
            pivot=A[k][j]
            for z in range(len(A[k])):
                A[k][z]=A[k][z]/pivot
            
            if k!=r:
                echange(A,k,r)
            
            for i in range(n):
                if i!=r:
                    val=A[i][j]
                    transvection(A,i,r,val)
            
            r=r+1
            
    res=[]
    for i in range(n):
        ligne=[]
        for j in range(n,2*n):
            ligne.append(A[i][j])
        res.append(ligne)
    return res

mat=[[1,2],[3,4]]
print(inverse_gauss_jordan(mat))
print("=====================================================")
for row in mat:
    print(row)