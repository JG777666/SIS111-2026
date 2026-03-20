def calculadora(num1,num2,operacion):
    if operacion == "+":
        return num1 + num2
    elif operacion == "-":
        return num1 - num2
    elif operacion == "*":
        return num1 * num2
    elif operacion == "/":
        if num2!=0:
            return num1 / num2
        return "No se puede dividir entre 0"
    else:
        return "Operacion no valida"
    
print("*******Calculadora*********")
num1=float(input("Introduzca el primer numero: "))
operacion=input("Introduzca una operacion(+,-,*,/): ")
num2=float(input("Introduzca el segundo numero: "))

print(calculadora(num1,num2,operacion))