# Ex.5
from exercicio_pratico3 import Livro

livro1 = Livro('Dom Casmurro','Machado de Assis', 1899)
livro1.emprestar()
print(f"Depois de emprestar (biblioteca): Livro disponível? {livro1.disponivel}")
print(livro1)

# Ex.7
ano_especifico = 1899
livros_disponiveis_ano = Livro.verificar_disponibilidade(ano_especifico)
print(f'Livros disponíveis em {ano_especifico}:  ')

if not livros_disponiveis_ano:
    print('Nenhum livro disponível nesse ano.')
else:
    for livro in livros_disponiveis_ano:
        print(livro)






 
