#MATCH CASE

opcao = input ('escolha um lanche:')
print(
    '''
1 - hamburguer
2 - pizza
2 - salada
'''
)

opcao = input('escolha um lanche:')
match opcao:
    case "1":
        print('hamburguer')
    case "2":
        print('pizza')
    case "3":
        print('salada')
    case _:
        print("opção Inválida!")


#EXEMPLO 2
nota = float(input('Informe a nota do aluno:'))
match nota:
    case 1| 2 |3: # n if 1 <= n <= 3:
        print('Desempenho Muito Baixo')
    case 4| 5 | 6: # n if 4 <= n <= 6:
        print('Razoável, mas precisa melhorar')
    case 7:
        print('Bom')
    case n if 8 <= n <= 10:
        print('excelente')
    case _:
        print('nota inválida!')
        
        



