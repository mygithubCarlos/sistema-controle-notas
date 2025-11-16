def ler_notas():
    notas = []
    for i in range(3):
        nota = float(input(f'Digite a {i + 1}ª nota: '))
        notas.append(nota)
    return notas

def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media

def verificar_situacao(media):
    if media >= 7:
        situacao = 'Aprovado'
    elif media >= 5:
        situacao = 'Recuperação'
    else:
        situacao = 'Reprovado'
    return situacao

def mostrar_resultado(nome, media, situacao):
    print(f'A média das notas de {nome} é {media:.2f}. Situação: {situacao}.')