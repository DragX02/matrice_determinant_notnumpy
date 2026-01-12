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

A=[
    [1, 2, 1, 0, 0],
    [2, 1, 1, 1, 0],
    [1, 0, 2, 2, 1],
    [2, 2, 1, 1, 3],
    [1, 0, 0, 2, 2]
]

B=[55, 65.5, 80, 117.5, 63.5]

inv=inverse_gauss_jordan(A)

prix=[]
for i in range(len(B)):
    total=0
    for j in range(len(B)):
        total=total+(inv[i][j]*B[j])
    prix.append(total)

noms=["Margherita", "Quatre-saisons", "Végétarienne", "Hawaïenne", "Napolitaine"]

for i in range(len(prix)):
    print(noms[i] + " : " + str(round(prix[i], 1)))