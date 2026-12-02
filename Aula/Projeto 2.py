import time
def criar_pergunta(num1, num2, operacao):
    if operacao == '+':
        resposta = num1 + num2
        texto  = f"{num1} + {num2}"
    elif operacao == "-":
        resposta = num1 - num2
        texto = f"{num1} - {num2}"
    elif operacao == "*":
        resposta = num1 * num2
        texto = f"{num1} x {num2}"
    elif operacao == "/":
        resposta = num1 / num2
        texto = f"{num1} / {num2}"
    else:
        return None, None
    return texto, resposta

def validar_resposta_numerica(texto):
    resposta_user = input(texto)
    if resposta_user.isdigit():
        return int(resposta_user)
    print("A resposta tem de ser um número!!")


def verificar_resposta(resposta, resposta_correta):
    return resposta == resposta_correta

def calcular_pontos(correto, numero_pergunta, dificultade = 1):
    if not correto:
        return 0
    base = 10 * numero_pergunta
    return base * dificultade

nome_do_jogador = input("Digite o nome do jogador: ")
print(f"olá {nome_do_jogador} bem vindo")
time.sleep(1)
print("quiz de matematica de 1 a 5")
time.sleep(1)
print("Cada pergunta certa vale pontos - as últimas valem mais!")

perguntas_dados = [
    (5, 3, "+"),
    (12, 7, "-"),
    (4, 6, "*"),
    (15, 8, "+"),
    (9, 7, "*"),
]


pontuacao_total = 0
respostas_certas = 0
respostas_erradas = 0

for numero, (n1, n2, op) in enumerate(perguntas_dados, start=1):
    texto_pergunta, respostas_certas = criar_pergunta(n1, n2, op)

    print(f"\nPERGUNTA {numero} de {len(perguntas_dados)}")
    print(f"  Quanto ´é {texto_pergunta}")

    resposta = validar_resposta_numerica(" A tua resposta: ")
    correcto = verificar_resposta(resposta, respostas_certas)
    pontos = calcular_pontos(correcto, numero)
    pontuacao_total += pontos
    if correcto:
        respostas_certas += 1
    else:
        respostas_erradas += 1
        print(f" pontuação acumulada: {pontuacao_total}")