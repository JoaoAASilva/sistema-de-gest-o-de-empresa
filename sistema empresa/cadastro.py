mes = []
 # eu pensei em colocar uma lista nessa versao do codigo pra ficar armazenado tudo
while True: # eu adicionei o while nesse codigo pra o sistema de repetiçâo permitice 
    #que o usuario escolhe-se qual função ele queira verificar

    print("\033[33m \n ==MENU==\033[m")
    print("\033[34m 1-cadastro\033[m") 
    print("\033[34m 2-ver relatorio\033[m")
    print("\033[34m 3-pra ver o maior e menor lucro \033[m")
    print("\033[34m 4-pra ver o prejuizo da empresa \033[m")
    print("\033[31m 5-pra sair \033[m")

    print('=='*20)
    opc= int(input("digite uma das opções acima pfv: "))# ele responsavel para escolher as funções de cada case
    match opc:
        case 1:
            print(f"{opc} cadastro")
            quantidade = int(input("digite quantos meses voce deseja registra: "))
            # variavel quantidade ela vai ser responsavel pra criar um repetitor 
            #determinado pelo usuario.
            print(mes)
            for i in range(quantidade):# ele vai se responsavel para roda a quantidade de vezes que você escolheu
                meses = input("digite um mes: ")
                receita = float(input("digite o valor da receita: "))
                despensa = float(input("digite o valor da dispensa: "))

                resultado = receita - despensa
                dados = {
                    "mes": meses, 
                    "receita": receita,
                    "despensa": despensa,
                    "resultado" : resultado
                }
                mes.append(dados)
        case 2:# que exibi todos os mes arq
            if not mes:
                print("nenhum dado cadastrado")
            else:
                print("\033[32m \n===relatorio===\033[")
                for m in mes:
                    print(f"mes:{m['mes']}")
                    print(f"receita:{m['receita']}")
                    print(f"despensa:{m['despensa']}")
                    print(f"lucros:{m['resultado']}")
                    print("°°"*20)
        case 3:# aqui vai exibir o maior e menor lucro.
            if not mes:
                print('nenhum dado quaradado')
            else:
                maior_lucro = mes[0]
                menor_lucro = mes[0]
                for m in mes:
                    if m["resultado"] > maior_lucro["resultado"]:# aqui vai ficar o maior lucro
                        maior_lucro = m
                    if m["resultado"] < menor_lucro["resultado"]:# aqui vai ficar menor lucro
                        menor_lucro = m
                print("\033[35m \n == LUCROS == \033[m")
                print(f"maior_lucro:{maior_lucro['mes']} | {maior_lucro['resultado']}")
                print(f"menor_lucro:{menor_lucro['mes']}| {menor_lucro['resultado']}")
        case 4:# essa pra analisar os prejuizos da empresa
            if not mes:
                print('nenhuma informação arquivada.')
            else:
                prejuizos = []

                for m in mes:
                    if m["resultado"] < 0:
                        prejuizos.append(m)
                if not prejuizos:
                    print("nenhum prejuizo registrado")
                else:
                    maior_prejuizo =prejuizos[0]
                    menor_prejuizo =prejuizos[0]
                    for m in prejuizos:
                        if m["resultado"] > maior_prejuizo["resultado"]:
                            maior_prejuizo = m
                        if m["resultado"] < menor_prejuizo["resultado"]:
                            menor_prejuizo = m
                    print("\033[34m \n ==Prejuizos==\033[m")
                    print(f"Maior prejuizo: {maior_prejuizo['mes']}| {maior_prejuizo['resultado']}")
                    print(f"Menor prejuizo: {menor_prejuizo['mes']}| {menor_prejuizo['resultado']}")
                    #OBSEVAÇÃO OS PREJUIZOS SO VÃO EXEBIR SE O RESUTADO FOR NEGATIVO CASO FOR POSITIVO 
                    #VAI APARECER Q NENHUM PREJUIZO FOI RESISTRADO
        case 5:
            print("\033[31m SISTEA FECHADO \033[m")
            break
        case _:
            print("\033[31m ESSA FUNÇÃO O SISTEMA RECONHECE TENTE AS OPÇÕES ABAIXO :/ \033[m")






