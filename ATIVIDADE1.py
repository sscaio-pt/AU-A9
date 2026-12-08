turma = []

## turma.append ({"nome" : "Caio", "idade" : 35})

##outra opção

## turma.append ({"nome": input("Digite o nome do aluno: "), "idade" : int(input("Digite a idade do aluno"))})

##outra opção

for i in range (2):
    turma.append ({"nome": input("Digite o nome do aluno: ")})
    nota1 = float (input("Digite a primeira nota do aluno: "))
    nota2 = float (input ("Digite a segunda nota do aluno: "))
    media = (nota1 + nota2) / 2
    turma [i]["media"] = media
    if media >=7:
        turma [i]["status"] = "Aprovado"
    elif media > 5 and media < 7:
        turma [i]["status"] = "Recuperação"
    else: 
        turma [i]["status"] = "Reprovado"

for aluno in turma:
   
    print(f"Nome:   {aluno["nome"]}")
    print(f"Média:  {aluno["media"]}")
    print(f"Status: {aluno["status"]}")
    