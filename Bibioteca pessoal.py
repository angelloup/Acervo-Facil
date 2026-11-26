#Bibioteca pessoal


#10 títulos por vez

inicial='''
Página inicial: 1 de 1
Organizado por: Última edição
'''

menu='''
a- Adicionar livro
e- Editar livro
p- Próxima página / única página
m- Mudar filtro
b- Buscar livro
x- Sair
'''

lista_de_livros = []


def pagina_inicial():
    print(inicial)
    print(f"1- {lista_de_livros[0]}")
    print(f"2- {lista_de_livros[1]}")
    print(f"3- {lista_de_livros[2]}")
    print(f"4- {lista_de_livros[3]}")
    print(f"5- {lista_de_livros[4]}")
    print(f"6- {lista_de_livros[5]}")
    print(f"7- {lista_de_livros[6]}")
    print(f"8- {lista_de_livros[7]}")
    print(f"9- {lista_de_livros[8]}")
    print(menu)


def i():
    print(f"{inicial}\n{menu}")

#Organizar por:
filtro='''
i- Página inicial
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
Digite a informação ou
i para voltar à página inicial.
'''

#escolher o que editar
def e():
    livro_escolhido = input("Qual livro quer editar? ")
    if livro_escolhido == "i":
        i()
    elif livro_escolhido in lista_de_livros:
        livro = open(f"{livro_escolhido}.txt", "r")
        ficha = livro.readlines()
        livro.close()
        print(f"A ficha do livro {livro_escolhido} atualmente está assim:\n{ficha}")
        info1 = input("Digite a informação que quer mudar. ")
        info2 = input("Digite a informação nova. ")
        ficha = ficha.replace(f"{info1}", f"{info2}")
        livro = open(f"{livro_escolhido}.txt", "w")
        livro.write(ficha)
        livro.close()
    print("Edição concluída com sucesso.")
    i()


    

#Ficha 0 do livro
ficha0='''
Título: nenhum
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

def novo_livro():
    nome_livro = input()
    novo_livro = open(f"{nome_livro}.txt", "a")
    ficha = ficha0.replace("Título: nenhum", f"Título: {nome_livro}")
    novo_livro.write(ficha)
    novo_livro.close()
    lista_de_livros.append(nome_livro)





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
pagina_inicial()
#Criar o arquivlo dos livros
livros = open("livros.txt","a")
livros.close()

entrada = input("")

if entrada == "a":
    print(nome)
    print(editar)
    editando = input("")
    if editando == "i":
        i()
    elif editanto == "e":
            e()

elif entrada == "p":
    print("Página 2 de 2")
elif entrada == "m":
    print(filtro)
elif entrada == "b":
    print("(Busca")
elif entrada == "x":
    print("Fechando boblioteca.")
else:
    print("Opção inválida.")


