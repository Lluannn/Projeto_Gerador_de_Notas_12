import pandas as pd
import random



# cria os dados
dados = {
    "Aluno": ["Caio", "Pedro", "Lucas","Helio","Santana","Godin","Kaka","Ricardo","Lucas","João","Filipi"],
    "Fisica": [8, 5, 9, 7, 5, 10, 10, 8, 7, 9, 7],
    "Artes": [6, 9, 6, 6, 10, 9, 6, 8, 7, 10, 6],
    "Portugues": [5, 8, 7, 6, 5, 10, 10, 9, 9, 9, 8]
}


# cria o DataFrame com as colunas
df = pd.DataFrame(dados)

# mostra o resultado
print(df)


# calcula a média de cada aluno
df["Média"] = df[["Fisica", "Artes", "Portugues"]].mean(axis=1).round(1)

# mostra o resultado
print(df)



# calcula a média de cada aluno
df["Média"] = df[["Fisica", "Artes", "Portugues"]].mean(axis=1).round(1)

# mostra a tabela completa
print(" Tabela de notas:")
print(df)

# encontra o aluno com maior média
melhor_aluno = df.loc[df["Média"].idxmax()]

print("\n Aluno com a maior média:")
print(melhor_aluno)