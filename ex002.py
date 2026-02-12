def valor_ingresso(x):
    if x < 12:
        return "R$ 10,00"
    elif x <= 18:
        return "R$ 15,00"
    else:
        return "R$ 20,00"

print("Valor do Ingresso com base na idade")
v = float(input("Digite a sua idade: "))
valor=valor_ingresso(v)
print(f"O valor do seu ingresso é: {valor}")  

#outra solução

def valor_ingresso(idade):
    if idade < 12:
        return "R$ 10,00"
    elif idade <= 18:
        return "R$ 15,00"
    else:
        return "R$ 20,00"

print("Valor do Ingresso com base na idade")
idade = int(input("Digite a sua idade: "))
print(f"Valor do ingresso R$ {valor_ingresso(idade)}")