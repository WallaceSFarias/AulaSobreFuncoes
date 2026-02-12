num = int(input("Digite um número para ver a sua tabuada: "))
cont = 1
print(f"Tabuada do {num}:")

while cont <= 10:
    resultado = num * cont
    print(f"{num} x {cont} = {resultado}")
    cont += 1
