import random;
def aleatorio(n):
    count =0
    pares=""
    impares=""
    for count in range(n):
        numero=random.randint(1,100)
        if numero %2==0:
            pares+=f"{numero} "
        else:
            impares+= f"{numero} "
        count+=1
    return f"Pares:{pares}\nimpares: {impares}"
        
n=int(input())
print(aleatorio(n))
