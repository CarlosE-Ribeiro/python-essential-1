#FUNÇÕES
#funções são utilizadas dentro dos algoritmos para pode dividir os problemas, fazemos decomposições dos problemas para que não haja problemas futuros com códigos extensos
#para criarmos nossas funções, devemos seguir o seguinte esqueleto:
#def nome-da-função():
#   corpo da função, ou seja, o que ela irá realizar 
def test():
    print('você está dentro da função')

#para que a função seja realizada pelo programa você precisa invoca-lá, ou seja, declara-lá
print('antes da função')
test()
print('depois da função')

#as funções não deve conter os nomes de variáveis utilizadas no algoritmo, ou seja, devem ser diferentes. Outro ponto importante é que você
#só pode invocar uma função depois de cria-la e não o contrario, como no exemplo a seguir:
#print('antes da função')
#test()
#print('depois da função')
#def test():
#    print('você está dentro da função')

#FUNÇÕES COM PARAMETROS
#alem de criar funções, você pode passar argumentos para essa função, para que na função você manipule as informações para obter uma saida 
def sum(number1, number2):
    print(number1 + number2)

number1 = int(input('digite o valor 1: '))
number2 = int(input('digite o valor 2: '))
sum(number1, number2)

#há diversar maneieras de você passar seus argumentos/parametros para a função, existem as posicionais, ou seja, tem que ser declarado conforme a invocação da função
def nome(first_name, last_name):
    print('meu nome é', first_name, last_name)

nome('john', 'wick')

#também existem as passagens por palavras-chaves, que seria a declaração dos parametros ao invocar a função (independente da ordem da declaração)
def nome(first_name, last_name):
    print('meu nome é', first_name, last_name)

nome(first_name='john', last_name='wick')
nome(last_name='dutton', first_name='alex')

#além disso você pode setar algumas informações em seus parametros, detalhe é que se passsar o parametro ele irá sobrescrever o argumento setado
def nome(first_name, last_name='dutton'):
    print('meu nome é', first_name, last_name)

nome(first_name='john')
nome(first_name='alex', last_name='wick')

#funções com return 
#return é uma palavra-chave do python que fara com que sua função retorna algo desejado ao ser invocado, também é utilizado para encerrar a função em algumas condições
def new_year(wishes = True):
    print("Três...")
    print("Duas...")
    print("Uma...")
    if not wishes:
        return
    print("Feliz Ano Novo!")

new_year() #saida com a mensagem de feliz ano novo, ou seja, não entra na condição
new_year(False) #saida não contem a mensagem de feliz ano novo porque entra na condição e executa o return

#além disso podemos também colocar expressões nos return, pois ela nada menos que o retorno da função
def test():
    return 23

num = test()
print('valor do retorno da função test é:', num)

#para que a função retorne um valor e você utilize o valor depois da função, é necessário que você atribui a ela uma variável
def exemplo():
    print('dentro da função')
    return 23

print('fora da função')
exemplo()
print('depois da função')

#função com None
#none é uma palavra-chave do python que representa um nada, ou seja, vazio. ela é utilizada para fazer comparação com variaveis e verificar seu estado interno (contem ou não) e também para reterno de função
def exemplo(n):
    if(n % 2 == 0): return True
    
print(exemplo(2)) #saida true
print(exemplo(1)) #saida false

#quando o assunto é variaveis e funções tem algumas observações a serem feitas, se você declara um variavel fora da função, a fuinção consegue utilizar essa variavel dentro dela, ou seja, reconhece, porém se
#dentro da função você modificar essa variável, fora do escopo da função ela não terá sofrido a alteração. Além disso, vale ressaltar que uma variável é declarada somente no escopo da função, ela não será 
#reconhecido pelo resto do algoritmo. Para isso temos as variaveis GLOBAL que são atendidas em todo o escopo do algoritmo, independende se esteja fora ou dentro da função, assim respeitando as modificações realizadas
def exemplo():
 global var
 var = 2
 print("alterando o valor da variavel utilizando 'global' ", var)

var = 1
print('antes da função o valor da variavel é: ', var)
exemplo()
print('agora o valor da variavel é: ', var)

#podemos utilizar varias funções para solucionar um problema, com a finalidade de que posssamo fragmentar em pedaços menores
#gerando IMC (indice de massa corporal) fazendo com que pegue libras, pés e polegadas, convertendo em quilos e metros, respectivamente
def lb_to_kg(lb):
    return lb * 0.4535923

def ft_to_mt(ft, inch = 0): #utilizando inch = 0 caso o usuario só entre com a informação de pés e sem polegadas
    return ft * 0.3048 + inch * 0.0254

def imc(weight, height):
    if height < 1.0 or height > 2.5 or weight <20 or weight > 200:
        return None
    return weight / height ** 2

weight = lb_to_kg(176)
height = ft_to_mt(5,7)
print(imc(weight, height))

#um conceito importante dentro da programação é a recursão que é nada mais que uma função/tarefas chamar ela mesma
#SEQUENCIA DE FIBONACCI é um exemplo perfeito, pois o seu resultado é apenas a soma dos seus antesessores, sendo 1, 1, 2, 3, 5, 8, 13, etc
def fibonacci(n):
    if n < 1 : None
    if n < 3 : 1

    num_1 = num_2 = 1 #primeiro e segundo elemento de fibonacci são iguais e iguais a 1
    soma = 0
    
    for i in range(3, n + 1):
        soma = num_1 + num_2
        num_1, num_2 = num_2, soma
    
    return soma

for n in range(1, 10):
    print(n, '->', fibonacci(n))

#TUPLAS
#as tuplas são como as listas, porém, com alguns detalhes muito importes, NÃO podem ser ALTERADAS, ou seja, não funciona o método de append, na tupla podemos reaslizare as seguintes coisas:
# saber o seu tamanho com a função len()
# podemos utilizar o + para unir duas tuplas
# podemos utilizar o * para multiplicar tuplas 
# podemos verficar se um item está comnpondo a tupla ou não com 'in' e 'not in'
tupla = (1, 10, 100) #caso for montar uma tupla com um único valor, é necessário colocar a virgula após o cacter, se não será defenida como uma variavel normal
tupla += (2, 20)
tupla *= 2
print(2 in tupla)
print(5 not in tupla)

#DICIONÁRIOS
#os dicionarios função um pouco diferente do que tuplas e listas, ele é composto por uma chave e um valor, a chave pode ser uma string e o valor um int/float, o contrário também funciona 
#além disso uma chave não pode atribuir dois valores, ou seja, é única 
dicionario = {'cachorro': 'dog', 'leão': 'lion', 'urso': 'bear', 'tigre': 'tiger'}
dicionario2 = {
    'lebron': 23, 
    'curry': 30, 
    'davis': 3, 
    'durant': 7 }
#o dicionario tem alguns funcionamentos difetentes, para incluir 'update()' items e percorrer por eles, pelos metodos de keys(), items() e values()
dicionario.update({'peixe': 'fish'})
dicionario2['doncic'] = 77
print(dicionario)
print(dicionario2)
del dicionario['cachorro'] #excluindo uma chave e consequentemente o seu valor

#metodo keys(), irá percorrer chave por chave
for chave in dicionario.key():
    print(chave, '->', dicionario[chave])

#metodo items(), irá percorrer por item a item
# OBSERVAÇÃO: percorre tanto a chave quanto o valor
for chave, valor in dicionario2.items(): #dessa forma é possível separar a chave do valor, porém e possível convocar somente a chave, mas o valor irá junto, pois ambos comp~em o item
    print(chave, '->', valor) 

#usamos o método sorted() para ordenar o nosso dicionário
print(sorted(dicionario2)) 

#metodo values(), esse metodo irá percorrer pelos valores do dicionario
for valor in dicionario2.values():
    print(valor)

#EXCEÇÕES
#quando iremos desenvolver um códigos estamos sujeitos a errar em sintaxe e o código não rodar, porém estamos sujeito a má interpretação do usuário e assim causar desconfoto tanto para o
#desenvovledor quanto para o usuário. Podemos lidar com esses erros de diversar formas, criando condições, mas quase sempre nos pregamos com uma exceção. Por exemplo, você quer que o usuário 
#entre com um número naturtal (inteiro e positivo) para mostrar para ele o seu reciproco, ou seja, 1 divido pelo valor de entrada, podemos fazer dessa forma:
numero = int(input('digite um valor natural para que apresentamos o seu reciproco: '))
print('a metade de ', numero, 'é: ', 1/numero)
#esse programa está sucetível a uma entrada do usuário, pois se ele não entrar com um int o código para de ser executado (beleza, poderiamos usar um loop e uma condição), para isso utilizaremos exceções
#os comandos try e except são justamente para isso
# TRY -> onde irá colcoar o algoritmo que suspeita que possa ocorrer um erro
# EXCEPT -> onde será tratada a exceção, podendo trabalhar o erro
try:
    numero = int(input('digite um valor natural para que apresentamos o seu reciproco: '))
    print('a metade de ', numero, 'é: ', 1/numero)
except:
    print('o numero inserido não é natural')
#você também pode criar mais de uma exceção, por exemplo, nesse caso o usuário poderia inserir um zero e fazer com que o numero acabasse com o programa, porem podemos criar quantos exceptions forem necessários, mas sem repeti-los
try:
    numero = int(input('digite um valor natural para que apresentamos o seu reciproco: '))
    print('a metade de ', numero, 'é: ', 1/numero)
except ValueError:
    print('o numero inserido não é natural')
except ZeroDivisionError:
    print('o programa não aceita 0 como resposta')
except: #esse except é o padrão, ou seja, não expecifica a excessão e por isso sempre deve ser o último
    print('algo de estranho aconteceu aqui ... Desculpe! ')

#EXCEÇÕES RECORRENTES

#ZeroDivisionError -> quando uma divisão que o zero é o divisor ou é indistiguível (operações com /, // e %)
#ValueError -> quando uma função recebe um argumento adequado, mas de valor inaceitável 
#TypeError -> quando você tenta aplicar dfados cuhoi tipo não pode ser aceito no contexto atual
#AttributeError -> ocorre entre duas ocasiões, quando tenta ativar um método que não existe com o qual está lidando
#SyntaxError -> ocorre quando uma linha de código viola a gramatico do python