#Bibioteca pessoal


#10 títulos por vez

inicial='''
Página inicial: 1 de 1
Organizado por: Última edição
'''

menu='''
a- Adicionar livro
p- Próxima página / única página
m- Mudar filtro
b- Buscar livro
x- Sair
'''
#Organizar por:
filtro='''
d- desistir (volta ao menu inicial)
1- Título
2- Autor(a/e)s
3- Gênero
4- Ano de publicação
5- Status de leitura (ultima atualização)
6- Local
'''
#Editar

#Menu de cadastro
#O mínimo necessário para cadastro é um título.
#O Menu vai aparecendo aos poucos.

editar='''
Digite a informação ou selecione uma opção:
d- Desistir
e- esqueci uma coisa
t- terminar
p- pula
n- novo
'''

#Ficha 0 do livro
ficha='''
Título: 0
Autor(a/e)s: Beltrana; Fulane; Ciclano
Gênero: agênero
Ano: 0000
Nº de páginas: 0
Língua: português
Status de leitura: não lido
Local: discreto sem local
Sinopse: um livro
Resumo: sem resumo por hoje
'''
#Nome do livro
nome = '''
Digite o nome do livro. É o mínimo que você precisa para um cadastro.
'''

#Autor(a/e)s

autor='''
b- buscar autor

Digite o nome do autor, ou busque por um autor anteriormente cadastrado.
'''


#Lista de autores
autores='''
Digite a primeira letra do primeiro nome.
'''
#Gênero
#Página 1
genero='''
0- Poesia
1- Boy's Love (BL)
2- Yaoi
3- Fantasia
4- Épico
5- Romance
6- Ficção científica
7- Sobrenatural
8- Terror
9- Histórico
'''

#Ano
ano='''
Digite o ano de publicação no formato aaaa.
Ou pare por aqui.
'''

#Nº de páginas
pagina='''
Digite o número de páginas do livro.
'''

#Língua
lingua='''
0- portugês
1- espanhol
2- inglês
3- japonês
4- coreano
5- LIBRAS
6-
7-
8-
9-
'''

#Status de leitura
status='''
O satatus de leitura padrão é não lido.
1- Não lido
2- Lendo
3- Lido
'''

#Local
#página 1
local='''
0- Discreto sem local
1- Casa de 
2- Estante
3- Caixa
4- Acervo pessoal
5- Drive
6- Computador
7- Celular
8- Kindle
9- Kobo
'''

#sinopse
sinopse='''
Digite ou (ctrl+shft+c) para colar uma sinopse pronta.
'''
#Resumo
resumo='''
Diga o que você achou do livro.
'''

print(inicial)
print("1-" )
print("2-" )
print("3-" )
print("4-" )
print("5-" )
print("6-" )
print("7-" )
print("8-" )
print("9-" )
print(menu)
livros = open("livros.txt","x")

livros.close()
entrada = input("")

if entrada == d:
    print(inicial)
elif entrada == "a":
    print(nome)
    print(editar)
    entrada2 = input("")
    livros = open("livros.txt","a")
    novolivro = open(entrada2, "x")
    novolivro.close()
    livros.close()
    print(f'O livro {entrada2} foi adicionado.')
    print(editar)
    entrada3 = input()
    if entrada3 == t:
        print(inicial)
