"""
Na Escola PythonVille, o professor quer registrar as notas dos alunos e depois consultar quem teve um bom desempenho.

Além disso, a coordenação precisa manter um registro organizado com essas informações para uso futuro.

O que você deve fazer:

1. Crie um programa que grave em um arquivo alunos.csv uma lista de alunos e suas notas.
2. Leia o arquivo alunos.csv e imprima apenas os alunos com nota maior ou igual a 7.0.
"""
import csv


alunos = {'Vinicius': 7.0, 'Ana': 4.0, 'Jorge': 9.5, 'Adam': 8.0}

with open('alunos.csv', 'w', newline='', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(['nome', 'nota'])
    for nome, nota in alunos.items():
        escritor.writerow([nome, nota])

with open('alunos.csv','r', newline='', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)
    for linha in leitor:
        if float(linha[1]) >= 7.0:
            print(f'Aluno: {linha[0]} | Nota: {linha[1]}') 