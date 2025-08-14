# 01 - Peça ao usuário para digitar uma frase e conte quantas vogais há nela
frase = input("Digite uma frase: ")
vogais = "aeiouAEIOU"
contagem = sum(frase.count(vogal) for vogal in vogais)
print(f"A frase tem {contagem} vogais.")

# 02 - Crie uma lista com 5 nomes e use um for para imprimir cada nome
nomes = ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"]
for nome in nomes:
    print(nome)

# 03 - Peça ao usuário uma frase e uma letra. Conte quantas vezes a letra aparece
frase = input("Digite uma frase: ")
letra = input("Digite uma letra: ")
contagem = frase.count(letra)
print(f"A letra '{letra}' aparece {contagem} vezes.")

# 04 - Some todos os números de uma lista
numeros = [1, 2, 3, 4, 5]
soma = sum(numeros)
print(f"A soma dos números é {soma}")

# 05 - Use while para criar uma lista com os 10 primeiros múltiplos de 3
multiplos = []
i = 1
while len(multiplos) < 10:
    multiplos.append(i * 3)
    i += 1
print(multiplos)

# 06 - Crie uma lista e imprima seus elementos na ordem inversa
lista = [10, 20, 30, 40, 50]
for item in reversed(lista):
    print(item)

# 07 - Substitua todas as letras "a" por "@" em uma string
texto = "Olá, mundo!"
novo_texto = texto.replace("a", "@")
print(novo_texto)

# 08 - Use um while para somar números digitados até que o usuário digite 0
soma = 0
while True:
    numero = int(input("Digite um número (0 para parar): "))
    if numero == 0:
        break
    soma += numero
print(f"A soma total é {soma}")