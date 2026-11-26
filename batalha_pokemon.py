import os
os.system('cls')

print("=== BATALHA POKEMON ===")


print("\nEscolha seu Pokemon:")
print("[1] Charmander")
print("[2] Squirtle")
print("[3] Bulbasaur")

escolha = int(input("Digite sua escolha: "))

if escolha == 1:
    pokemon = "Charmander"
elif escolha == 2:
    pokemon = "Squirtle"
elif escolha == 3:
    pokemon = "Bulbasaur"
else:
    pokemon = "Charmander"
    print("Opcao invalida! Charmander foi escolhido.")

print("\nVoce escolheu", pokemon + "!")
print("O computador escolheu Pikachu!")


vida_jogador = 100
vida_computador = 100

while vida_jogador > 0 and vida_computador > 0:

    print("\n=== MENU DE BATALHA ===")
    print("Sua vida:", vida_jogador)
    print("Vida do computador:", vida_computador)

    print("\n[1] Atacar")
    print("[2] Curar")
    print("[3] Fugir")

    acao = int(input("Escolha sua acao: "))

    if acao == 1:
        print("\nVoce atacou!")
        vida_computador = vida_computador - 20

        if vida_computador > 0:
            print("O Pikachu atacou!")
            vida_jogador = vida_jogador - 15

    elif acao == 2:
        print("\nVoce utilizou uma cura!")

        vida_jogador = vida_jogador + 10

        if vida_jogador > 100:
            vida_jogador = 100

        print("Sua vida foi recuperada!")

        print("O Pikachu atacou!")
        vida_jogador = vida_jogador - 15

    elif acao == 3:
        print("\nVoce fugiu da batalha!")
        break

    else:
        print("\nOpcao invalida! Tente novamente.")

print("\n=== FIM DA BATALHA ===")

print("Sua vida:", vida_jogador)
print("Vida do Pikachu:", vida_computador)

if vida_jogador <= 0:
    print("Voce perdeu! O Pikachu venceu!")

elif vida_computador <= 0:
    print("Parabens! Voce venceu o Pikachu!")

else:
    print("Voce fugiu da batalha!")
