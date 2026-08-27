print("═" * 50)
print("   🛸 PLAY LAB — MISSÃO: TERMINAL MAL-ASSOMBRADO")
print("═" * 50)
print()
print("Tripulante, um fantasma está assombrando este terminal.")
print("Ele deixou 3 enigmas escondidos no sistema.")
print("Sua missão: decifrar as pistas. O sistema vai calcular")
print("automaticamente se sua resposta bate — mostrando a")
print("MARGEM DE ERRO, sem revelar se você acertou ou errou.")
print()
input("Pressione ENTER para iniciar o protocolo de acesso...")
print()


print("╔════════════════════════════════════╗")
print("║       TERMINAL FANTASMA            ║")
print("║      PROTOCOLO: COFRE_00X          ║")
print("╚════════════════════════════════════╝")
print()


resposta1=67
print("enigma 1: o miguel tem 100 anos e ele e gay entao tire o numero das letras do alfabeto da palavra gay ")
r1 = input()
resposta2=24
print("enigma 2: o miguel fez 67 anos ontem quantos anos ele tinha no dia 24 de agosto de 2026")
r2 = input()
resposta3=6780
print("enigma 3: o mc parodia fez 6767 anos em 2013, quantos anos ele tem hoje")
r3 = input()

acertos = 0

if (int(r1) == resposta1):
    acertos == acertos + 1

if (int(r2) == resposta2):
    acertos == acertos + 1

if (int(r3) == resposta3):
    acertos == acertos + 1

print("voce acertou:", acertos)