'''
Nome: Carlos Silva
Curso: Programação Python SENAC RJ
 Atividade Prática: Sistema de Controle de Notas
'''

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


while True:
    nome_aluno = input('Digite o nome do aluno: ')
    lista_notas = ler_notas()
    media_aluno = calcular_media(lista_notas)
    situacao_aluno = verificar_situacao(media_aluno)
    mostrar_resultado(nome_aluno, media_aluno, situacao_aluno)
    continua = input('Deseja sair? (s/n) ').strip().lower()
    while continua not in ['s', 'n', 'sim', 'não']:
        print('Opção inválida.')
        continua = input('Deseja sair? (s/n) ').strip().lower()
    if continua in ['s', 'sim']:
        break
    print()