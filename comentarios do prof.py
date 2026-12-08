atividade 1:

turma = []

for i in range(3):
    turma.append({"nome": input("Digite o nome do aluno: ")})
    nota1 = float(input("Digite a primeira nota do aluno: "))
    nota2 = float(input("Digite a segunda nota do aluno: "))
    media = (nota1 + nota2) / 2
    turma[i]["media"] = media
    if media >= 7:
        turma[i]["status"] = "Aprovado"
    elif media > 5 and media < 7:
        turma[i]["status"] = "Recuperação"
    else:
         turma[i]["status"] = "Reprovado"
print("\n")    
#printar separadamente o nome, a media e o status de cada aluno?

#Em um "for i in range(x)" estatico normal o contador i fara literalmente uma contagem
#começando do valor 0 para 1 para 2 etc, e assumindo o valor deste numero
#exemplo: primeiro loop o contador esta em 0, logo o valor da variavel contador i sera 0
for i in range(3):
    print(f"O nome do {i+1}ª aluno: {turma[i]["nome"]}")
    print(f"A media do {i+1}ª aluno: {turma[i]["media"]}")
    print(f"O Status final do {i+1}ª aluno: {turma[i]["status"]}")

#Neste caso o for sera para contar a quantidade de items dentro do objeto "turma" (ou seja contar cada
#dicionario dentro da lista turma) e neste caso o contador "aluno" assumira o valor de cada item do objeto
#lista.
#exemplo: primeiro loop, o contador "aluno" assumira o valor do primeiro item(dicionario) da lista
for aluno in turma:
    print(f"Nome do aluno: {aluno["nome"]}")
    print(f"Media do aluno: {aluno["media"]}")
    print(f"Status final do aluno: {aluno["status"]}")


atividade 2:

candidatos = []

for i in range (3):
    nome = input("Digite o nome do candidato: ")
    nascimento = input("Digite a data de nascimento do candidato(AAAA/MM/DD): ")
    telefone = int(input("Digite o telefone do candidato (somente os numeros): "))
    formacao = input("Digite a formação do candidato: ")
    idade = int(input("Digite a idade do candidato: "))
    if idade >= 18:
        candidatos.append({"nome": nome, "nascimento": nascimento, "telefone" : telefone,
                           "formacao": formacao, "idade": idade})
    else:
        print("Candidato menor de dezoito anos e não elegivel")
        print("\n")

contador = 1
for participante in candidatos:
    print(f"Candidato {contador}:")
    print("nome: ",participante["nome"])
    print("Data de nascimento: ",participante["nascimento"])
    print("telefone: ",participante["telefone"])
    print("formacao: ",participante["formacao"])
    print("idade: ",participante["idade"])
    contador =+ 1