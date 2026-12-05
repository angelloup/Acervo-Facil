#Biblioteca pessoal


#10 títulos por vez

inicial='''
BIBLIOTECA PESSOAL

Página inicial
'''

menu='''
Menu de opções:
a- Adicionar livro
e- Editar livro
p- Próxima página
v- Voltar página
m- Mudar filtro
b- Buscar livro
s- Sair
Escolha uma opção acima.

'''
#Mudar filtro

#Organizar por:
filtros='''
i- Página inicial
1- Título
2- Autor(a/e)
3- Gênero
4- Ano de publicação
5- Status de leitura
6- Local
'''

#filtro simples
filtrim='''
1- de A a Z
2- de Z a A
3- os últimos serão os primeiros
'''

editar='''
Digite a informação ou
i para voltar à página inicial.
'''

#Ficha 0 do livro
ficha0='''0- Título: nenhum
1- Autor(a/e)s: esquecido
2- Gênero: esqueci
3- Ano: 0000
4- Nº de páginas: 0
5- Língua: português
6- Status de leitura: não lido
7- Local: discreto sem local
8- Sinopse: um livro
9- Resumo: sem resumo por hoje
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
numero_paginas='''
Digite o número de páginas do livro.
'''

#Língua
lingua='''
0- português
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
O status de leitura padrão é não lido.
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
Digite ou (ctrl+shift+c) para colar uma sinopse pronta.
'''
#Resumo
resumo='''
Diga o que você achou do livro.
'''


#criar arquivo com títulos
ler_livros = open("livros.txt", "a")
ler_livros.close()

#ler os títulos dos livros e fazer uma lista
ler_livros = open("livros.txt", "r")
lista_de_livros = ler_livros.read().splitlines()
ler_livros.close()


lista_menus = [] #["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "i", "a", "b", "e"]
filtro_atual = lista_de_livros[::-1]
ordem = "cadastro"

def m():
    global filtro_atual, pagina, ordem
    ordem = escolha
    print(filtrim)
    escolha = input("Escolha um número correspondente a uma opção. ")
    if escolha == "1":
        filtro_atual.sort()
        ordem = "A a Z"
    elif escolha == "2":
        ordem = "Z a A"
        filtro_atual.sort(reverse=True)
    elif escolha == "3":
        ordem = "cadastro"
        filtro_atual = lista_de_livros[::-1]
    else:
        print("Opção inválida.")
        return
    pagina = 1
    

pagina = 1
def i():
    global ordem
    if ordem == "1":
        nome_ordem = "A a Z"
    elif ordem == "2":
        nome_ordem == "Z a A"
    else:
        nome_ordem == "Nome de cadastro"

    print(f"\n\n\n\n")
    print(f"{inicial}\nPágina: {pagina}\nOrdenado por: {nome_ordem}")
    inicio = (pagina - 1) * 10
    fim = inicio + 10
    n = 0
    for livro in filtro_atual[inicio:fim]:
        print(f"{n}- {livro}")
        n += 1
    print(menu)


        

def b():
    busca = input("Digite o título do livro completo.")
    busca = busca.strip()
    for livro in lista_de_livros:
        if busca.lower() == livro.lower():
            busca = livro
    if busca in lista_de_livros:
        abrir = open(f"{busca}.txt","r")
        ficha = abrir.read()
        print(ficha)
        abrir.close()
    else:
        print("Não encontrei esse livro, não. Ou não tem ou você digitou errado.")
        i()

#Editar

#Menu de cadastro
#O mínimo necessário para cadastro é um título.
#O Menu vai aparecendo aos poucos.



#escolher o que editar
def editar():
    lista_menus = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "i", "a", "b", "e"]
    print(lista_de_livros)
    livro_escolhido = input("Qual livro que editar?")
    livro_escolhido = livro_escolhido.strip()
    for livro in lista_de_livros:
        if livro_escolhido.lower() == livro.lower(): #evita repetição
            livro_escolhido = livro
            break
    if livro_escolhido not in lista_de_livros:
        print("Achei isso daí não, visse.")
        return
    if livro_escolhido == "i": #página inicial
        return
    else:
        if livro_escolhido in lista_de_livros:
            livro = open(f"{livro_escolhido}.txt", "r")
            ficha = livro.read()
            print(f"A ficha do livro {livro_escolhido} atualmente está assim:\n{ficha}")
            livro.close()
            ficha = ficha.splitlines()
            selecao = input("Digite o número da informação que quer mudar. \nOu 'i' para voltar ao menu inicial.")
            if selecao >= len(ficha) or selecao not in lista_menus:
                print("Opção não encontrada.")
                return
            if selecao == "i":
                return
            else:
                selecao = int(selecao)
                nova_info = input("Digite a nova informação: ")
                linha = ficha[selecao]
                partir = linha.split(": ", 1)
                troca = f"{partir[0]}: {nova_info}"
                ficha[selecao] = troca
                livro = open(f"{livro_escolhido}.txt", "w")
                for info in ficha:
                    livro.write(f"{info}\n")
                livro.close()
                print("Edição concluída com sucesso.")
    lista_menus = []
    return
        
    




def a():
    global pagina
    nome_livro = input("Digite o nome do livro que quer cadastrar. ")
    if nome_livro =="i":
        print("Esse nome não pode escolher.")
    if "/" in nome_livro:
        print("O título não pode ter / tira isso daí.")
    nome_livro = nome_livro.strip()
    if nome_livro == " ":
        print("Ou digita um título ou esquece.")
        return
    for livro in lista_de_livros:
        if nome_livro.lower() == livro.lower():
            print(f"Este livro já foi cadastrado.\nEdite ou cadastre um novo livro.")
        return
    novo_livro = open(f"{nome_livro}.txt", "a")
    ficha = ficha0.replace("Título: nenhum", f"Título: {nome_livro}")
    novo_livro.write(ficha)
    novo_livro.close()
    lista_de_livros.append(nome_livro)
    filtro_atual[:] = lista_de_livros[::-1]
    if ordem == "1":
        filtro_atual.sort()
    elif ordem == "2":
        filtro_atual.sort(reverse=True)
    
    salvar = open("livros.txt", "a")
    salvar.write(nome_livro + "\n")
    salvar.close()
    pagina = 1
    

while True:
    i()
    entrada = input("")
    if entrada == "a": #Adicionar livro
        a()
    elif entrada == "e": #Editar livro
        editar()
    elif entrada == "p": #Próxima página
        if pagina * 10 < len(lista_de_livros):
            pagina = pagina + 1
        else:
            print("Não tem mais páginas.")
    elif entrada =="v": #Voltar página
        if pagina > 1:
            pagina -= 1
        else:
            print("Não tem página antes dessa.")
    elif entrada == "m": #Mudar filtro
        m()
    elif entrada == "b": #Buscar livro
        b()
    elif entrada == "s": #Sair
        print("Fechando biblioteca.")
        break
    else:
        print("Opção inválida.")


