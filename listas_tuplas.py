# lista com 5 nomes e mostrar apenas o primeiro e o último nome
#0 → é o primeiro item da lista
#-1 → é o último item da lista

# nomes = ["Julia", "Manuela", "Carlos", "Ana", "Pedro"]

# print(nomes[0])
# print(nomes[-1])


#adicionar e remover intem da lista

# frutas = ["Banana", "Pera", "Maça", "Manga"]

# frutas.append("Melancia")
# frutas.remove("Banana")
# print(frutas)



#tupla com 4 cores e tente acessar a cor na posição 2.

# cores = ("Marrom", "Branco", "Cinza", "Rosa", "Preto")

# print(cores[2])


# converter uma lista em tupla e depois uma tupla em lista

# lista = [1, 2, 3, 4]
# tupla_convertida = tuple(lista)  # transforma lista → tupla

# tupla = ("a", "b", "c")
# lista_convertida = list(tupla)   # transforma tupla → lista

# print(tupla_convertida)
# print(lista_convertida)

#pedir para o usuário digitar 3 números, coloque esses números em uma lista e exiba a soma deles
numeros = []

num1 = int(input("Digite um número: "))
num2 = int(input("Digite um número: "))
num3 = int(input("Digite um número: "))

numeros.append(num1)
numeros.append(num2)
numeros.append(num3)
soma = sum(numeros)

print("A soma é: ", soma)

