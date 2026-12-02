"""
Hora da Prática — Aula 04 (Classe Livro)
1) Crie uma classe chamada Livro com um construtor que aceita os parâmetros titulo, autor e ano_publicacao. Inicie um atributo chamado disponivel como True por padrão.

2) Na classe Livro, adicione um método especial __str__ que retorna uma mensagem formatada com o título, autor e ano de publicação do livro. Crie duas instâncias da classe Livro e imprima essas instâncias.

3)  Adicione um método de instância chamado emprestar à classe Livro que define o atributo disponivel como False. Crie uma instância da classe, chame o método emprestar e imprima se o livro está disponível ou não. 

4) Adicione um método estático chamado verificar_disponibilidade à classe Livro que recebe um ano como parâmetro e retorna uma lista dos livros disponíveis publicados nesse ano.

5) Crie um arquivo chamado biblioteca.py e importe a classe Livro neste arquivo.

6) No arquivo biblioteca.py, empreste o livro chamando o método emprestar e imprima se o livro está disponível ou não após o empréstimo.

7) No arquivo biblioteca.py, utilize o método estático verificar_disponibilidade para obter a lista de livros disponíveis publicados em um ano específico.

8) Crie um arquivo chamado main.py, importe a classe Livro e, no arquivo main.py, instancie dois objetos da classe Livro e exiba a mensagem formatada utilizando o método __str__.
"""

class Livro:
# Ex. 1
    livros=[]
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = True
        Livro.livros.append(self)
      

# Ex. 2
    def __str__(self):
        return f'Livro: {self.titulo} | Autor: {self.autor} | Ano de Publicação: {self.ano_publicacao}'

# Ex. 3
    def emprestar(self):
        self.disponivel = False

# Ex. 4
    @staticmethod
    def verificar_disponibilidade(ano):
        livros_disponiveis = []
        for livro in Livro.livros:
            if livro.ano_publicacao == ano and livro.disponivel:
                livros_disponiveis.append(livro)
        return livros_disponiveis

    
# --- Testes ---
# Ex. 2
if __name__ == '__main__':
    # Ex.6
    livro2 = Livro('O Cortiço', 'Aluísio Azevedo', 1890)
    print(livro2)
    # Ex. 3
    livro3 = Livro('Torto Arado', 'Itamar Vieira Junior', 2019)
    print(f'Antes de emprestar: O Livro está disponível?: {livro3.disponivel}')
    livro3.emprestar()
    print(f'Depois de emprestado: O Livro ainda está disponível?: {livro3.disponivel}')


    
    
    

