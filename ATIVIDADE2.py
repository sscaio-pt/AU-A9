candidatos = [] 


for i in range (5):
    nome = input("Nome do candidato: ")
    nascimento = int (input ("Data de nascimento do candidato: "))
    idade = int (input ("Idade do candidato: "))
    email = (input("E-mail do candidato: ")) 
    telefone = (input("Telefone do candidato: ")) 
    formação = (input("Formação do candidato: "))
    if idade >= 18:
        candidatos.append({"nome": nome, "nascimento": nascimento, "telefone": telefone, "formação": formação, "idade": idade})
    else: 
        print (Cadidato menor de dezoito anos)

    contador = 1
    for participantes in candidatos:
        print (f"Candidato {contador}:")
        print ("nome: ")    