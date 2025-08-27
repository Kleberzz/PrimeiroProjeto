import random

print("🎲 Bem-vindo ao Jogo de Adivinhação! 🎯")
print("Tente adivinhar o número entre 1 e 100.")

# Gera número aleatório
numero_secreto = random.randint(1, 100)

tentativas = 0

while True:
    tentativa = input("Digite o seu palpite: ")
    
    if not tentativa.isdigit():
        print("❌ Por favor, digite apenas números.")
        continue

    tentativa = int(tentativa)
    tentativas += 1

    if tentativa < numero_secreto:
        print("🔻 Muito baixo. Tente novamente.")
    elif tentativa > numero_secreto:
        print("🔺 Muito alto. Tente novamente.")
    else:
        print(f"✅ Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
        break
    