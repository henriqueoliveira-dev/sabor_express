import os 

restaurantes = [
    {"nome": "Restaurante da Praça", "categoria": "Japonesa", "ativo": False},
    {"nome": "Pizza Suprema", "categoria": "Pizza", "ativo": True},
    {"nome": "Sabor da Vila", "categoria": "Comidas Brasileiras", "ativo": False}
]

def exibir_nome_do_progrma():

    print("""

    ░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
    ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
    ╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
    ░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
    ██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
    ╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░    
    """)

def exibir_opcoes():
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Alternado restaurante")
    print("4. sair\n")

    return int(input("Ecolha uma opção:"))

def finalizar_app():
    exibir_subtitulo("Finalizando o app...")

def voltar_ao_menu_principal():
    input("\nDigite uma tecla para voltar ao menu principal... ")
    main()

def opcao_invalida():
    print("Opçao inválida. Por favor, escolha uma opção válida.\n")
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto) + 3)
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    '''
    Esssa função é responsavel por cadsatrar um novo restaurante
    '''
    exibir_subtitulo("Cadastro de nvos restaurantes") 
    nome_do_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite nome da categoria do restaurante {nome_do_restaurante}:")
    dados_do_rstaurante ={'nome':nome_do_restaurante,
    'categoria':categoria, 'ativo':False}
    restaurantes.append(dados_do_rstaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadsatrado com sucesso!\n")
    voltar_ao_menu_principal()

def listar_restaurante():
    exibir_subtitulo("Listado restanutrates: ")


    print(f'{"Nome do resaturante ".ljust(22)} | {"Catgoria".ljust(22)}|Status')
    for restaurante in restaurantes:   
        nome_do_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = 'ativado' if restaurante["ativo"] else 'desativado'
        print(f"- {nome_do_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")

    voltar_ao_menu_principal()

def alternar_estado_do_restaurante():
    exibir_subtitulo("Alternado o estado do restaurante")
    nome_do_restaurante = input("Digite o nome do reurante que deseja altera: ")
    
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_do_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_do_restaurante}foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_do_restaurante} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
        print("o restaurante não foi encontrado.")        

    voltar_ao_menu_principal()

def escolher_opcao(opcao_escolhida):
    
    try: 
        if opcao_escolhida == 1:
           cadastrar_novo_restaurante()

        elif opcao_escolhida == 2:
             listar_restaurante()

        elif opcao_escolhida == 3:
             alternar_estado_do_restaurante()

        elif opcao_escolhida == 4:
            finalizar_app()    

        else:
            opcao_invalida()

              

    except ValueError:
        opcao_invalida()

def main():
    os.system('cls')
    exibir_nome_do_progrma()
    opcao_escolhida = exibir_opcoes()
    escolher_opcao(opcao_escolhida)


if __name__ == "__main__":
    main()


