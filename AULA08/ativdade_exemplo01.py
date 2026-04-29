# Crie uma função que receba um numero e pela função calcula o dobro do numero

def dobro(a):
    resultado = a * 2
    return resultado

def quadrado(a):
    resultado = a * a
    return resultado

# inicio
numero = int(input("Entre com um número para receber o seu dobro: "))

respdobro = dobro(numero)
print(f"O dobro de {numero} é {respdobro}")
respquadra = quadrado(numero)
print(f"O quadrado de {numero} é {respquadra}")