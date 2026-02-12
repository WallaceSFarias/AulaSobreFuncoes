def situacao_final(x):
    if x>=7:
        return "Aprovado"
    elif x>=5:
        return "Em recuperação"
    else:
        return "Reprovado"
    
print ("Situação Final do Aluno")
m=float(input("Digite a média final: "))
media=situacao_final(m)
print(f"Sua situação é:{media}")