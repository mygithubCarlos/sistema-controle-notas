'''
Nome: Carlos Silva
Curso: Programação Python SENAC RJ
 Atividade Prática: Sistema de Controle de Notas
'''

while True:
    nome = input('Digite o nome do aluno: ')
    notas = []
    for i in range(3):
        nota = float(input(f'Digite a {i + 1}ª nota: '))
        notas.append(nota)
    media = sum(notas) / len(notas)
    if media >= 7:
        situacao = 'Aprovado'
    elif media >= 5:
        situacao = 'Recuperação'
    else:
        situacao = 'Reprovado'
    print(f'A média das notas de {nome} é {media:.2f}. Situação: {situacao}.')
    continua = input('Deseja sair? (s/n) ').strip().lower()
    while continua not in ['s', 'n', 'sim', 'não']:
        print('Opção inválida.')
        continua = input('Deseja sair? (s/n) ').strip().lower()
    if continua in ['s', 'sim']:
        break
    print()