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

nb_var=0
nb_eq=0

while True:
    nb_var=int(input("Combien de variables ? "))
    nb_eq=int(input("Combien d'équations ? "))
    
    if nb_var!=nb_eq:
        print("Erreur : La matrice doit être carrée pour être inversée (variables != équations)")
    else:
        break

A=[]
B=[]
print("Entrez les coefficients:")
for i in range(nb_eq):
    row=[]
    print("Equation " + str(i+1))
    for j in range(nb_var):
        val=float(input("Coeff x" + str(j+1) + " : "))
        row.append(val)
    const=float(input("Résultat équation : "))
    B.append(const)
    A.append(row)

inv_A=inverse_gauss_jordan(A)

solutions=[]
for i in range(nb_var):
    somme=0
    for j in range(nb_var):
        somme=somme + (inv_A[i][j] * B[j])
    solutions.append(somme)

print("Solutions :")
for i in range(len(solutions)):
    print("x" + str(i+1) + " = " + str(solutions[i]))