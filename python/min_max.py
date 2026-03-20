def mayor(a,b,c):
    if a>b and a>c:
        return(f"{a} es el mayor")
    elif b>a and b>c:
        return(f"{b} es el mayor")
    else:
        return(f"{c} es el mayor")

def menor(a,b,c):
    
    if a<b and a<c:
        return(f"{a} es el menor")
    elif b<a and b<c:
        return(f"{b} es el menor")
    else:
        return(f"{c} es el menor")
    
a=int(input("Introduzca el primer numero: "))
b=int(input("Introduzca el segundo numero: "))
c=int(input("Introduzca el tercer numero: "))    
print(f"{mayor(a,b,c)} y {menor(a,b,c)}")


























#a=float(input("Introduzca el primer numero"))
#b=float(input("Introduzca el segundo numero"))
#c=float(input("Introduzca el tercer numero"))

#if a>b and a>c:
#    print(a, "es el mayor")
#elif b>a and b>c:
#    print(b, "es el mayor")
#elif c>a and c>b:
#    print(c,"es el mayor")
#else:
#    exit()
    
#if a<b and b<c:
   # print(a,"es menor")
#elif b<a and b<c:
    #print(b,"es menor")
#elif c<a and c<b:
#   print(c,"es menor")
#else:
#    exit()