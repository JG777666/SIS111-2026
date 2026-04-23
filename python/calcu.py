#Crear un programa que muestre un menu interativo con las siguientesd opciones:
#Sumar,restar,multiplicae, dividir, salir,
#El usuario debe poder elegir una opcion del menu y luego introducir los numeros, el programa debe mostrar el resultado correspondiente
#y volver a mostrar el menu hasta que el usuario elija la opcion de salir
#si el usuario elige una opcion invalida, el programa debe mostrar un mensaje de error

def calcu():
    print("**********************CALCULADORA**********************")
    print("********** ELGIGE UNA OPCION **********")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

def pedirnum():
    lista=[]
    print("Escribe los numeros para la operacion: ")
    print("Presiona solo ENTER para terminar")
    
    while True:
        dato=input("Numero: ")
        
        if dato=="":
            break
        try:
            lista.append(float(dato))
        except ValueError:
            print("Dato inavalido")
    return lista

def suma(nums):
    res=0
    for i in nums:
        res+=i
    return res

def resta(nums):
    res=nums[0]
    for i in nums[1:]:
        res-=i
    return res

def multi(nums):
    res=1
    for i in nums:
        res*=i
    return res

def div(nums):
    res=nums[0]
    for i in nums[1:]:
        if i==0:
            return "No se puede dividir entree 0"
        res/=i
    return res

while True:
    calcu()
    op=input("Seleccione una opcion: ")
    if op=="5":
        break
    if op not in ["1", "2", "3", "4"]:
        print("Opción inválida.")
        continue
    
    numeros=pedirnum()
    if len(numeros)<2:
        print("Debes ingresar al menos 2 números.")
        continue
    if op=="1":
        print(f"La suma es: {suma(numeros)}")
    elif op=="2": 
        print(f"La resta es: {resta(numeros)}")
    elif op=="3":
        print(f"La multiplicacion es: {multi(numeros)}")
    elif op=="4":
        print(f"La division es: {div(numeros)}")
        