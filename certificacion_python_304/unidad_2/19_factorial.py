#Alma
def factorial(numero):
    if numero < 0:
        raise ValueError("El numero no debe de ser nagativo")
    elif numero==0:
        return 1
    else:
        return numero*factorial(numero-1)
print(factorial(-1))
print(factorial(0))
print(factorial(1))