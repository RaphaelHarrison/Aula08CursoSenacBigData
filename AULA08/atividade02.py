# dados de altura e peso de uma ou mais pessoas e desse para calcular o IMC, alem disso gostaria q fosse informado a classificação correspondente
# IMC = peso/ altura * altura

def imc(a,b):
    resultado = a / (b * b)
    return resultado

estado = True
while estado == True:
    peso = float(input("Entre com o peso do paciente: ")) 
    altura = float(input("Entre com a altura do paciente: ")) 
    resposta = imc(peso,altura)
    if resposta < 16.9:
        print("Muito abaixo do peso\n")
 
    elif resposta < 18.4:
        print("Abaixo do peso\n")

    elif resposta < 24.9:
        print("Peso normal\n")

    elif resposta < 29.9:
        print("Acima do peso\n") 

    elif resposta < 34.9:
        print("Obesidade grau 1\n")

    elif resposta < 40:
        print("Obesidade grau 2\n")
 
    else:
        print("Obesidade grau 3\n")
        
    print("Deseja repetir?")
    continua = input("Resposta: ").upper()
    if continua == "N":
        estado = False   
    