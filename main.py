'''
Nome: Carlos Silva
Curso: Programação Python SENAC RJ
 Atividade Prática: Sistema de Controle de Notas
'''

from funcoes import ler_notas, calcular_media, verificar_situacao, mostrar_resultado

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