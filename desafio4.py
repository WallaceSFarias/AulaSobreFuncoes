#Determinar o maior de três números
def maior(a,b,c):
    if a>b>c or a>c>b:
        return a
    elif b>a>c or b>c>a:
        return b
    else:
        return c
print ("Qual número é o maior?")
n1=int(input("Digite o primeiro número: "))
n2=int(input("Digite o segundo número: "))
n3=int(input("Digite o terceiro número: "))
num = maior(n1,n2,n3)
print(f"O maior número é {num}")