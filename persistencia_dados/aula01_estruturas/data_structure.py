filmes_favoritos = ['O Hobbit', 'Senhor dos Aneis', 'Ratattouile'] # ex1:criando uma lista de filmes favoritos
datas_que_assisti = ('27/12/2017', '15/9/2015', '13/5/2007') # ex2:criando uma tupla com as datas que assisti os filmes

filmes_assistidos = {
    'O Hobbit': '27/12/2017', 
    'Senhor dos Aneis': '15/9/2015', 
    'Ratattouile': '13/5/2007'
}

for filme, data in filmes_assistidos.items(): # iterando sobre o dicionário, pegando a chave e o valor
    print(filme, data)