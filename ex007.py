def verificarNumero(x):
    if x > 0:
        return "positivo"
    elif x < 0:
        return "negativo"
    else:
        return "nulo"
print("Verifique se o número é positivo negativo ou nulo")
n=float(input("Digite o número: "))
num=verificarNumero(n)
print(f"O número é {num}")
