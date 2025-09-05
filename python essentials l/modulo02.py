#printando coisas na tela com a função print
print('hello world')
print("hello world")
print('hello', 'world')
print("hello", "world")
print("hello", 'world')

#prin com algumentos de palavra-chave
#end
print('meu nome é', 'Carlos', end=' ')
print('aluno de engenharia')

print("meu nome é", "Carlos", end=", ")
print('aluno de engenharia')

#sep
print('meu', 'nome', 'é', 'carlos', sep=' ')
print('meu', 'nome', 'é', 'carlos', sep='*')

#sep e end
print('meu', 'nome', 'é', 'carlos', sep='_', end='\n')
print('sou', 'aluno', 'de', 'engenharia', sep=' ', end='*')

#prática 01 - a saída esperada é: Programação***Essenciais***em...Python
print('programação', 'essenciais', 'em', sep='***', end='...')
print('python') 

#números octais 
#se um valor inteiro for precido por um (0o ou 0O) ele será tratado como um valor octal.
print('valor octal:', 0o123)

#números hexadecimais
#se um valor inteiro for precido por um (0x ou 0X) ele será tratado como um valor hexadecial.
print('valor hexadecimal:',0x123)

#strings
#para usar símbolos quando estiver utilizando aspas simples (''), basta utilizar o caracter de escape (\)
#caso queira usar apostrofe, pode usar o caracter de escape ou apenas utilizar a aspas duplas para alocar a string.
print('I\'m carlos eduardo')
print("I'm carlos eduardo")

#booleanos
#utilizados para saber a verecidade de uma sentença na lógica imposta, ou seja, tem opções de saída positiva (True) ou negativa (False)
#OBSERVAÇÃO: sempre utilizar com a primeira letra maiuscula
print(True > False)
print(True < False)

#operadores básicos 
# + (adição)
# - (subtração)
# * (multiplicação)
# / (divisão)
# // (divisão com numero inteiro [arredondada])
# % (restante [módulo])
# ** (exponenciação) 

print(23 // 10)
print(23 % 10)
print(3 ** 2)

#lista de prioridades para os operadores 
# 1° - ** (exponenciação)
# 2° - + e - (adição e subtração) [unário]
# 3° - *, /, // e % (multiplicação), (divisão), (divisão arredondada) e (restante) 
# 4° - + e - (adição e subtração) [binário]

print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)

print((2 % -4), (2 % 4), (2 ** 3 ** 2))

#variaveis
#OBSERVAÇÃO: para realizar a declaração de variáveis em python não é necessário fazer a declaração do seu tipo.
teste = 1
print(teste)

teste = 2.5
print(teste)

teste = 'and'
print(teste)

teste = False
print(teste)

nome = 'carlos'
idade = 24
profissao = 'estudante'
print(nome, idade, profissao)

print('meu nome é:' + nome)

#operadores de atalho
#são utilizados com o intuito de deixar o algoritmo menos repetitivo, utilizado como uma forma de simplificação
#OBSERVAÇÃO: a simplificação é muito simples, é apenas você colocar o operador antes do sinal de igual.
var = 2

var = var + 2
var += 2 

var = var / 2
var /= 2

var = var - ( 5  / 2 + 4)
var -= ( 5  / 2 + 4)

#------------------------------------------------------------
#PRÁTICA 01 - conversor de millas para quilomêtros
milles = 3
quilometers = 5

#convertendo de milhas para quilomêtros
milles *= 1.63 #lembrando que é similar à millas = millas * 1.63 
#convertendo de quilomêtros para milhas
quilometers /= 1.63 #lembrando que é similar à quilometers = quilometers / 1.63 

print( '3 milhas são ' ,  round(milles,2) , 'quilomêtros')
print( '5  quilometros são ' ,  round(quilometers,2) , 'milles')
#OBSERVAÇÃO: a função round é usada para expecificar a quantidades de caracteres após a virgula
#------------------------------------------------------------

#função input
#função que é utilizada para armazenar uma variável/dado do usuário (inicia-se a interção com usuários)

var = input()
print(var)

var = input('digite uma variavel qualquer: ')
var *= 2
print(var)

#sempre que pedir uma variavel ela será tratada como uma string, para definir como um valor é necessário fazer a seguinte conversão
#converções podem ser feitas para int, float e string (str).
var = int(input('digite um valor: '))
var *= 2
print(var)

#o sinal de adição para operações que utilizam string carrega uma função de concatenação
firstname = input('digite seu primeiro nome: ')
lastname =input('digite seu último nome: ')
print('seu nome completo é:'+ firstname + lastname)

#o sinal de multilicação para opeções que utilizam string carrega uma função de replicação
teste = "james" * 5
print(teste)

#a função type retorna o tipo da sua variavel
print(type(teste))

#---------------------------------
#PRÁTICA 02 - RELATÓRIO DE SAÍDA 
#cenário é que o usuário deve insirir a hora em que usuário entra (0h a 23h), o minuto (0 a 59) e insirir uma quantidade de minutos
#a quantidade pode ser relativamente alta, por exemplo usuário coloca 12h17min e insere uma espera de 59min, a saída será 13:16

#pedindo para o usuário entrar com os dados
hours = int(input('insira a hora de entrada: '))
minutes = int(input('insira o minuto de entrada: '))
wait = int(input('insira o tempo em espera (minutos): '))

#calculando o tempo de permanência
minutes += wait #somando os minutos totais
hours = hours + minutes // 60 #fazendo que só some na hora a quantidade diviível por 60
minutes %= 60 #deixando os minutso em padrão de 0 59
hours %= 24 #deixando as horas no padrão de 0 a 23

print('a hora de saída é ', hours, ':', minutes)
#---------------------------------