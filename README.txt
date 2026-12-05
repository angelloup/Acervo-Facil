ACERVO FÁCIL
README.txt

= Nome completo =
Angel Rodrigues de Santana
2026.2 - Programação I (LC)

= Descrição do projeto =
O Acervo Fácil é um caderninho de biblioteca pessoal em modo texto. Ele guarda os
livros que eu tenho, onde cada um está e o que eu achei dele, tudo direto no
terminal, sem banco de dados e sem instalar nada.

Você navega 10 títulos por vez, pode ordenar por título (A a Z, Z a A ou pela
ordem de cadastro), buscar um livro pelo nome, cadastrar um novo e editar
qualquer campo da ficha de um livro que já está lá.

Cada livro tem uma ficha com 10 campos: título, autor(a/e)s, gênero, ano, número
de páginas, língua, status de leitura, local, sinopse e resumo.

= Como executar, passo a passo =
1. Tenha o Python 3 instalado (eu rodei no 3.14, mas qualquer 3 serve).
2. Baixe ou clone este repositório e entre na pasta dele.
3. Abra o terminal nessa pasta.
4. Rode o programa:

   python3 biblioteca_pessoal.py

5. Escolha uma opção do menu e aperte Enter:

   a - Adicionar livro
   e - Editar livro
   p - Próxima página
   v - Voltar página
   m - Mudar filtro (ordenação)
   b - Buscar livro (mostra a ficha completa)
   s - Sair

Dica de quem escreveu: o menu sempre volta pra página inicial depois de cada
ação, então se perder é só olhar o que está na tela.

= Bibliotecas utilizadas =
Nenhuma. Nem usei: só o que já vem no Python (input, print e open). Não precisa
de pip install nem de nada instalado.

= Arquivos de dados =
O programa cria os arquivos sozinho na primeira execução, na mesma pasta do
código:
- livros.txt - a lista com o nome de todos os livros cadastrados. É o índice.
- <nome do livro>.txt - um arquivo por livro, com a ficha completa dele.

Esses arquivos não estão no repositório porque nascem do uso. Não apague o
livros.txt: sem ele o programa não encontra as fichas. Para editar, use a opção
"e" do menu, não abre no bloco de notas.

= Divisão das responsabilidades =
Eu fiz tudo, por isso está tão desarrumado. Não repara na bagunça. A interface,
o cadastro, a busca, a edição, os filtros e os arquivos .txt foram todos feitos
por mim, Angel Rodrigues de Santana.

(Se for olhar o histórico de commits, vai ver que eu fui ajustando a edição de
livros e a ordenação na véspera da entrega. Aprendi no processo.)
