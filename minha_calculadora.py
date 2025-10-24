# Calculadora de Médias 

print("=== Calculadora de Média ===")

# Listas (vetores)
nomes = []     
notas = []        
medias = []      

# Loop para cadastrar os 3 alunos
for i in range(3):
    nome = input(f"\nDigite o nome do aluno {i + 1}: ")
    nomes.append(nome)

    # Cria um vetor para as notas deste aluno
    notas_aluno = []
    for j in range(3):
        nota = float(input(f"Digite a nota {j + 1} de {nome}: "))
        notas_aluno.append(nota)
    
    notas.append(notas_aluno)

    # Calcula a média e armazena
    media = sum(notas_aluno) / len(notas_aluno)
    medias.append(media)

# Mostra os resultados
print("\n=== Resultados ===")
for i in range(3):
    print(f"\nAluno: {nomes[i]}")
    print(f"Notas: {notas[i]}")
    print(f"Média: {medias[i]:.2f}")

    if medias[i] >= 7:
        print("Situação: Aprovado")
    elif medias[i] >= 5:
        print("Situação: Recuperação ")
    else:
        print("Situação: Reprovado ")

