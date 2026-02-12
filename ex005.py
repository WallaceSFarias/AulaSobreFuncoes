def desconto(x):
    if x >= 500:
        return x*0.09
    elif x>= 200:
        return x*0.08
    else:
        return x*0.07

print("Cálculo do Desconto de um produto")
v=float(input("Digite o valor do produto: "))
valor=desconto(v)
print(f"O desconto é de {valor:.2f}")

#outra solução

def desconto(x):
    if x >= 500:
        return x*0.09
    elif x>= 200:
        return x*0.08
    else:
        return x*0.07
preco=float(input("Digite o valor do produto: "))
print(f"O desconto é de R$ {desconto(preco):.2f}")
