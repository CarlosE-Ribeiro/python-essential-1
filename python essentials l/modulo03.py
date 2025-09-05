#OPERADORES DE COMPARAÇÃO

# == é utilizado como comparador de igualdade, ou seja, comparação para se A é igual (==) a B
#python consegue saber a coerência entre 2 e 2.(float), portanto, 2 == 2. (true)
#além do comparar a ingualdade, podemos fazer as seguinte comparações:
# != (diferança)
# < (menor que)
# > (maior que)
# <= (menor que ou igual)
# >= (maior que ou igual)

#FUNÇÕES IF-ELSE
#funções if-else são para atribuir condições ao nosso algoritmo, ou seja, caso determinada ação faça X, se não faça Y
#OBSERVAÇÃO: para cada if-else, ambos devem estar na mesma identação do código.

# if o clima estiver bom:
#   sair para passear
# else:
#   ficar em casa

#além de criar uma condicional, é possível criar condicionais aninhadas, ou seja, uma dentro da aula.

# if o clima estiver bom:
#   if tiver dinheiro:
#       sair para passear
#   else:
#       ficar em casa
# else:
#   if você tiver carro:
#       vai ao cinema
#   else:
#       assista filme na casa

#também temos a função  ELIF que é a abreviação de else-if. utilizada para verificar mais de uma condição e parar quando somente uma for satisfeita

# if o clima estiver bom:
#   sair para passear
# elif tiver chovendo:
#   fica em casa:
# elif tiver nublado:
#   pratique um esporte
# else:
#   fique lendo livros

#--------------------- PRÁTICA 01 -------------------------
#ANALISANDO DOIS NÚMEROS DADOS PELO USUÁRIO E AVALIANDO QUAL DELES É O MAIOR 
print('ANALISANDO QUAL VALOR DIGITADO É MAIOR')
number1 = input('digite o primeiro valor: ')
number2 = input('digite o segundo valor: ')

if number1 > number2:
    bigger = number1
else:
    bigger = number2

print('o maior valor digitado foi:', bigger)

#também há uma outra forma de você escrever o condicional, apenas aplicando : após a condição e seguir o código na mesma linha
print('ANALISANDO QUAL VALOR DIGITADO É MAIOR')
number1 = input('digite o primeiro valor: ')
number2 = input('digite o segundo valor: ')

if number1 > number2: bigger = number1
else: bigger = number2

print('o maior valor digitado foi:', bigger)

#ANALISANDO TRÊS NÚMEROS DADOS PELO USUÁRIO E AVALIANDO QUAL DELES É O MAIOR
print('ANALISANDO QUAL VALOR DIGITADO É MAIOR')
number1 = input('digite o primeiro valor: ')
number2 = input('digite o segundo valor: ')
number3 = input('digite o terceiro valor: ')

#função max retorna o maior valor dentro dos parâmetros passados para a função
bigger = max(number1, number2, number3)

print('o maior valor digitado foi: ', bigger)
#-------------------------------------------------------------

#LOOPS 

#WHILE
#while é uma função que irá realizar uma atividade enquanto a condicional não for estabelicida
#OBSERVAÇÃO: assim como nas funcões condicionais (if-else) a identação do algoritmo deve ser respeitada, ou seja, somente o que estiver identado será executado
#while (enquanto) x > 100 (condicional):
#   incremente x += 1 ()

#jogo do jogo secreto 
secret_number = 23

print('DISCOVER THE SECRET NUMBER')
choice_number = int(input('insert a integer number or -1 for out: '))

#criando o laço de repetição com a condição de achar o numero secreto
while choice_number != secret_number:
    if choice_number == -1:
        exit()
    choice_number = int(input('insert a integer number or -1 for out: '))

#sabendo se um número é ímpar ou par 
odd_number = 0
even_number = 0

print('ODD AND EVEN NUMBER COUNTER')
user_number = int(input('insert a integer number or -1 for out: '))

#fazando o laço de repetição 
while user_number != -1:
    if (user_number % 2) == 1: #verificando se um número é ímpar, ou seja, divisivel por 2
        odd_number += 1
    else:
        even_number += 1

    user_number = int(input('insert a integer number or -1 for out: '))

print('you inserted ', odd_number, 'odd numbers', end= ' ')
print('and inserted ', even_number, 'even numbers')

#FOR
# o loop for tem uma diferença do while, ele não precisa de uma condicional para executar o loop, na verdade ele é estabelacido para 'rodar' uma quantidade exata de vezes
#OBSERVAÇÃO: o for também pode ser usado para percorer dados e item a item.

#para utilizar o for, inicialmente utiliza-se com a função range(), uma função que ira nos auxiliar na quantidade de vezes que desejamos que repita nosso loop
for i in range(10):
    print('valor de i é: ', i) #notamos que irá aparecer valores de 0 a 9, pois range() sempre inicia do 0

#a função range() pode ser atribuida com DOIS parametro 
for i in range(2,10):
    print('valor de i é: ', i) #notamos que apareceram valores no intervalo de 2 a 9, pois passamos o parametro de qual número deve iniciar e qual deve finalizar (n-1)

#a função range() pode ser atribuida com TRÊS parametros
for i in range(2,10,2):
    print('valor de i é: ', i) #com três parâmetros notamos que valores continuam de 2 a 9, porém tendo um intervalo de 2 em 2 (terceiro parâmetro)

#BREAK dentro dos loops
#break tem o comportamento de 'quebrar' o fluxo do loop, ou seja, por mais que não tenha encerrado, ele irá 
for i in range(10):
    if i == 3:
        break
    print('dentro do loop, valor de i é ', i) 
print('fora do loop') #saida: 1, 2, 3...fora do loop

#CONTINUE dentro dos loops
#continue tem o comportamento de 'pular' o fluxo do loop, ou seja, ele pula a etapa e depois termina o ciclo inteiro 
for i in range(10):
    if i == 3:
        continue
    print('dentro do loop, valor de i é ', i)
print('fora do loop') #saida: 1, 2, 4, 5, 6, 7, 8, 9...fora do loop

#OPERADORES LÓGICOS 
#OBSERVAÇÃO: para entender sobre operadores lógicos é necessário saber sobre lógica e ter conhecimento sobre tabela verdade

#operador AND
#operandor and é um operador de conjunção, na língua portuguesa é como nosso 'e' 
#sua saída analisa seus arguntos e para que a mesma seja verdade, é necessário que todos argumentos sejam verdadeiros.
#exemplo:
# false and true -> false
# true and true -> true

#operador OR
#operador or é um operador de disjunção, na língua portuguesa é como nosso 'ou' 
#sua saída analisa seus argumentos e para que sua saída seja verdadeira, precisa que somente um dos argumentos sejam verdadeiro.
# exemplo:
# false or true -> true 
# true or true -> true

#operador XOR
#operador xor é exclusive or, na linguá portuguesa é 'ou exclusivo' 
#a sua saída tem um comportamento de veracidade quando os argumentos de entradas são diferentes.
# exemplo:
# false xor false -> false
# false xor true -> true
# true xor false -> true 
# true xor true -> false


#operador NOT
#operado not é um operador de inversão, na linguá portuguesa é nosso 'não' 
# ele inverte o valor que sucede a sua chamada.
#exemplo: 
# not(false) -> true
# not(true) -> false 

#OBERVAÇÃO: acima foi representado operações lógicas, ou seja, o valor pode ser 0 (false) ou 1 (true).
#para realizar OPERAÇÕES BIT A BIT, ou seja, números binários 'mais complexos' (100101), precisamos utilizar os seguintes operadores?
    #AND -> & (E COMERCIAL)
    #OR -> | (PIPE)
    #XOR -> ^ (CIRCUNFLEXO)
    #NOT -> ~ (TIL)

#LISTAS
#lista é uma variável onde você consegue declarar mais de uma variavel, criando apenas uma. 
#exemplo; você precisa criar um diario que ira atrubuir 5 notas de um alunos, no lugar de criar 5 variaveis, poderá criar uma que indexa as 5.
notas = [8, 9, 8, 10, 9] #declaração de uma lista (atribuindo valores a ela)

#você consegue manipular alguns dados da lista, vale lembrar que o primeiro componete da lista é 0
print('os valores das notas são: ', notas)

#para mudar um valor expecífico da nota, basta dizer o index dele
notas[3] = 10 
print('as notas atualizadas: ', notas)

#além de indexes positivos, podemos usar os negativos que serão referentes ao final da lista, ou seja, o -2 é o penúltimo elemento
# notas[-2]
print(notas[-2])

#também consgue igualar os valores da lista passando seus index
notas[1] = notas[3]
print('notas com a segunda atualização: ', notas)

#além de manipular algumas informções da lista, podemos obter algumas informações com algumas funções do próprio python

#função LENGHT
#estão função nos rertorna o comprimento da nossa lista
print('o tamanho da lista notas é: ', len(notas))

#função DELETE
#esta função permite que apoaguemos elementos da lista, assim diminuindo o seu tamanho
del notas[4]
print('o tamanho da lista notas é: ', len(notas))

#método APPEND
#método append irá inserir um valor a lista que le for convada e irá inserir o valor final que lhe for passado como parâmetro
notas.append(9)
print('lista com a terceira atualização: ', notas)

#método INSERT
#um pouco diferente do append, o insert você consegue dizer qual posição deseja inserir seu novo valor, ou seja, soir argumentos são passados, a posição e o valor.
notas.insert(3, 9)
print('lista com a quarta atualização: ', notas)

#for é um grande aliado das listas, em todos os sentindos; inserção, atualização e até exclusão de listas

list = [] #iniciando uma lista vazia 
for i in range(5):
    list.append(i+1)
print(list)

#uma curiosidade que pode ajudar bastate é a inserção INVERSA
list = []
for i in range(5):
    list.insert(0, i+1)
print(list)

#uma maneira de você trocar valores de suas variáveis simultaneamente e bem facíl é a seguinte:
list = [1, 2, 3, 4, 5]
#supanhamos que você precisa que o terceiro index tenha o valor do primeiro e o segundo o valor do quinto:
list[3], list[2] = list[0], list[4]
#OBSERVAÇÃO: primeiro você declara as que você irá substituir e depois os valores que desejam que elas tenham.


#-------------ATIVIDADE PRÁTICA------------------
# ORDENAÇÃO DE LISTAS
# muita das vezes trabalhar com uma lista ordenada ajuda você a trabalhar de uma maneira eficiente

# ORDENAÇÃO EM  BOLHAS (BUBBLE SORT) 
#ordenação em bolhas consiste em comparar seus vizinhos (adjacentes) e deslocar conforme a sua necessidade:
# crescente - verificar se o primeiro elemento é maior que o segundo, se sim, trocar!
# decrescente - verificar se o primeiro elemento é menor que o segundo, se sim, trocar!
#sabendo dessa informação, pode-se realizar uma ordenação, que pode ser eficiente em pequenas listas.

list = [8, 12, 7, 3, 4]
swapp = True

print('a lista desordenada é: ', list)

while swapp:
    swapp = False
    #rodando loop do comprimento da lista - 1 porque o último elemento não precisa ser comparado com nada.
    for i in range(len(list) - 1):
        #fazendo a comparação entre o primeiro elemento e o segundo.
        if list[i] > list[i + 1]:
            swapp = True
            #trocando caso o primeiro elemento seja maior que o segundo.
            list[i], list[i+1] = list[i+1], list[i]

print('a lista ordenada é: ', list)
#---------------------------------------------------

#felizmente python é uma linguagem muito versátil podemos utilizar os métodos de ordenção apenas chamando o metodo sort
list = [23, 63, 56, 100, 99, 25, 0, 2, 4]
list.sort()
print(list)

#operação de FATIAR
#sabendo que uma lista pode ser extremamente grande e nem sempre será necessária analisar a lista completa
#é possivel fazer um fatiamento na lista e analisar somente um pedaço da mesma 
#OBSERVAÇÃO: muito intuitivo você igualar os valores da lista da seguinte forma:
# list_2 = list_1
#porém não funciona assim para as listas, diferente de uma declaração comum, ao declarar uma lista você está alocando um local na memória onde a lista é armazenada
# nessa parte que entra o fatiamento, ele permite que você passe o conteúdo de uma lista para outra e não somente o seu nome e local de armazenamento

# Copiar a lista inteira.
list_1 = [1]
list_2 = list_1[:]
list_1[0] = 2
print (list_2)

# Copiando parte da lista.
list = [10, 8, 6, 4, 2]
new_list = list[1:3] #passando os parâemtros [inicio:fim]
print(new_list)

#fatiadores com index negativos
list = [10, 8, 6, 4, 2]
list = list[1:-1] #lembrar que o parâmetro sempre irá passar o start, porém não irá incluir o end
print(list)

#para simplificar o fatiamento caso você queira incluir desde o inicio ou do intervalo até o final pode ser feito da seguinte maneira 
#list[star:] entende que irá percorrer até o final da lista
list = [10, 18, 26, 14, 23]
list[2:]
print(list)

#list[:end] entende que irá percorrer desde o inicio da fila
list = [10, 18, 26, 14, 23]
list[:3]
print(list)

#fatiamento com a função del 
#além de fatiamento ser usado para exibir, ela também pode se juntar ao del e apagar um certo intervalo da lista
list = [10, 8, 6, 4, 2]
del list[2:]
print(list)

#OBSERVAÇÃO: se você não usar o intervalo ou index desejado a ser excluído e colocar somente o nome da variável, você apaga a deleta
list = [10, 8, 6, 4, 2]
del list
print(list)

#operador IN 
#podemos verificar se uma elemento esta na nossa lista utilizando uma sintaxe muiito simples e com  saída booleana
# elemento IN list
list = ['apple', 'banana', 'avocado', 'kiwi']
print('banana' in list) #true

#operador NOT IN
#também podemos verificar se um objeto não está na lista, também de maneira simples e com a saída booleana
list = ['apple', 'banana', 'avocado', 'kiwi']
print('strawberry' not in list) #true

#--------------------- ATIVIDADE DA SESSÃO --------------------
#verificar se uma elemento dentro da lista está ocorrendo mais de uma vez e excluir, listar os números que foram excluídos.
list = [2, 10, 23, 2, 5, 5, 6, 70, 9, 70, 10, 3, 6, 88, 100]
cont = 0

for i in range(len(list) - 1):
    if i in list:
        del list[1]
        cont += cont

print('foram excluidos ', cont, 'da lista')
print('a lista sem duplicada ficou: ',list)
#--------------------------------------------------------------

#lista de compressão
#python permite que usemos uma siatxe simples para preencher listas com elementos
list = ['exemple' for i in range(10)]
print(list)

#atrubindo condições a lista compressa
squares = [x ** 2 for x in range(10)] #lista com o n^2 do 0 ao 9
squar = [x for x in squares if x % 2 != 0 ] #printando somente os valores impares
print(squar)

#MATRIZES
#matrizes consiste em listas dentro de listas, ou seja, uma iteração, podendo ser exemplicada como um tabuleiro de xadrez, que possui linhas e colunas
board = []
for i in range(8):
    row = ['EMPTY' for i in range (8)]
    board.append(row)

#podemos também escrever ambas das listas em forma de compressão
board = [['EMPTY' for i in range(8)] for j in range(8)]

#para poder manipular você pode lembrar como um jogo de xadrez, ou seja, passar a coordenada da linha e a da coluna
print(board[7][5])
print(board[1][8])
print(board[3][3])