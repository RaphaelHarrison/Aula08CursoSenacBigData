# Crie uma função que receba o peso total de peixes pescados no dia, verifique se houve excesso, calcule e retorne o valor da multa(se houver) e mostre a mensagem correspondente na tela

def peso(a):
        excedente = a - 100
        multa = excedente * 4
        return multa
    

peso_pesca_dia = float(input("Entre com o peso total da pesca: "))
if peso_pesca_dia > 100:
    valor_multa = peso(peso_pesca_dia)
    print(f"Infelizmente passou do limite. A multa é de {valor_multa:.2f}")
else:
    print("Sem multa.")