def paridade(x):
    if x % 2 == 0:
        return "par"
    else:
        return "ímpar"

print("Esse número é par ou ímpar")
n=float(input("Digite o número: "))
num=paridade(n)
print(f"O número é {num}")

    