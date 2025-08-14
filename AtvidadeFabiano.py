# Exercício 01
saldo = 100.00
valor_compra = 50.00

if saldo >= valor_compra:
    saldo -= valor_compra
    print(f"Compra realizada! Novo saldo: R${saldo:.2f}")
else:
    print("Saldo insuficiente para realizar a compra.")

# Exercício 02
nota1 = 8.5
nota2 = 7.0
nota3 = 6.5
media = (nota1 + nota2 + nota3) / 3

if media >= 7:
    print(f"Aluno aprovado com média {media:.2f}")
else:
    print(f"Aluno reprovado com média {media:.2f}")

# Exercício 03
valor_produto = 200.00
percentual_desconto = 10
valor_desconto = valor_produto * (percentual_desconto / 100)
valor_final = valor_produto - valor_desconto

print(f"Valor original: R${valor_produto:.2f}")
print(f"Desconto: R${valor_desconto:.2f}")
print(f"Valor final: R${valor_final:.2f}")

# Exercício 04
numero = 10

if numero > 0:
    print("O número é positivo.")
elif numero < 0:
    print("O número é negativo.")
else:
    print("O número é zero.")

# Exercício 05
frase = "Python é uma linguagem poderosa"

print(frase.upper())
print(frase.replace("poderosa", "incrível"))
print(f"Começa com Python? {frase.startswith('Python')}")

# Exercício 06
frutas = ["maçã", "banana", "laranja", "uva", "manga"]

if "uva" in frutas:
    print("Uva está presente na lista!")
else:
    print("Uva não está na lista.")

# Exercício 07
carrinho = ["leite", "pão", "queijo"]
carrinho.append("ovos")
carrinho.remove("pão")

print("Itens no carrinho:", carrinho)

# Exercício 08
precos = [29.90, 15.50, 45.00, 10.25]
total = sum(precos)

print(f"O valor total da compra é: R${total:.2f}")

# Exercício 09
nome = "João"
sobrenome = "Silva"
idade = "25"

frase_completa = f"Meu nome é {nome} {sobrenome} e tenho {idade} anos."
print(frase_completa)

# Exercício 10
numeros = []

if not numeros:
    print("A lista está vazia.")
else:
    print(f"A lista contém {len(numeros)} elementos.")