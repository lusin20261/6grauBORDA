print("==================BIENVENIDO==================")
print("")
while True:
    print("")
    print("¿que operacion quieres realizar?")
    print("1. radicacion")
    print("2. potencia")
    print("3. division")
    print("4. multiplicacion")
    print("5. resta")
    print("6. suma")
    print("7. salir")
    opcion = input("que opcion: ")

    if opcion == "1":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la radicacion es : ",num1**(1/num2))

    elif opcion == "2":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la potencia es : ",num1**num2) 

    elif opcion == "3":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la division es : ",num1/num2)

    elif opcion == "4":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la multiplicacion es : ",num1*num2)

    elif opcion == "5":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la resta  es : ",num1-num2)

    elif opcion == "6":
        num1 = input ("ingerese el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingrese el segundo numero:") 
        num2 = int(num2)  
        print("la suma  es : ",num1+num2)

    elif opcion == "6":
        print("¡gracias por usar la calculadora!")
        break

    else:
        print("Opcion incorrecta.Vuelva a intentar")

    print ("========================================")
    print ("=========HASTA PRONTO===================")
    print ("========================================")    







        