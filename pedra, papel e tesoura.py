# pedra papel e tesoura

import random
def obter_escolha_usuario():
    while True:
        escolha = input("Escolha pedra, papel ou tesoura: ").lower()
        if escolha in ["pedra", "papel", "tesoura"]:
            return escolha
        else:
            print("Escolha inválida. Por favor, tente novamente.")
def obter_escolha_computador():
    opcoes = ["pedra", "papel", "tesoura"]
    return random.choice(opcoes)
def determinar_vencedor(usuario, computador):
    if usuario == computador:
        return "Empate!"
    elif (usuario == "pedra" and computador == "tesoura") or \
            (usuario == "papel" and computador == "pedra") or \
            (usuario == "tesoura" and computador == "papel"):
        return "Você venceu!"
    else:
        return "O computador venceu!"
def main():
    print("Bem-vindo ao jogo Pedra, Papel e Tesoura!")
    escolha_usuario = obter_escolha_usuario()
    escolha_computador = obter_escolha_computador()
    print(f"Você escolheu: {escolha_usuario}")
    print(f"O computador escolheu: {escolha_computador}")
    resultado = determinar_vencedor(escolha_usuario, escolha_computador)
    print(resultado)
if __name__ == "__main__":
    main()
