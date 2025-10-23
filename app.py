import os

restaurantes = [{'nome': 'Praça', 'categoria': 'japonesa', 'ativo':False},
                 {'nome': 'pizza surprema', 'categoria': 'italiana', 'ativo': True},
                 {'nome': 'Cantina', 'categoria': 'italiana', 'ativo': False}]


def exibir_nome_do_programa():   
    '''Exibe o nome do programa'''       
    print('Sabor Express\n')

def exibir_opcoes():
    '''Exibe as opções de escolha '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    exibir_subtitulo('Finalizar app')

def voltar_ao_menu_principal( ):
    '''Solicita uma tecla para voltar ao menu principal'''
    input('\nDigite uma tecla para voltar ao menu principal: ')
    main()

def opcao_invalida():
    '''Exibe que a opção está errada'''
    print('Opção inválida!\n')
    voltar_ao_menu_principal( )

def exibir_subtitulo(texto):
    '''Exibe o subtitulo da opção escolhida'''
    os.system('cls')
    linha = '*' * (len (texto) + 4 )
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    '''Essa função é responsável por cadastrar um novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria

    Output: 
    - Adciona um novo restaurante a lista de restaurantes
    
    '''
    exibir_subtitulo('Cadastro de novos restaurantes')
    categoria = input (f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    print(f'o restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    voltar_ao_menu_principal( )

def listar_restaurantes():
    '''Lista os restaurantes cadastrados

    Output:
    - Exibe a lista de restaurantes na tela    
    '''
    exibir_subtitulo('Listando os Restaurantes\n')
    print(f"{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status")
    for restaurante in restaurantes :
     nome_do_restaurante = restaurante['nome']
     categoria = restaurante['categoria']
     ativo = 'ativado' if restaurante['ativo'] else 'desativado'
     print(f'- {nome_do_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    voltar_ao_menu_principal( )


def alternar_estado_restaurante():
    ''' Alterna estado do restaurante

    Inputs: 
    -Nome do restaurante    
    Outputs:
    - Exibe mensagem indicando o sucesso da operação
    '''
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante = input ('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes :
        if nome_restaurante == restaurantes['nome']:
            restaurante_encontrado = True
            restaurante ['ativo'] = not restaurante ['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante ['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
       print('O restaurante não foi encontrado')


    voltar_ao_menu_principal()

def escolher_opcao():
    ''' Solicita e executa a opção escolhida pelo usuário

    Outputs: 
    - Executa a opção escolhida pelo usuário
    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
                                                                                                          
        def finalizar_app():
            exibir_subtitulo('Finalizar app')

        if opcao_escolhida == 1 :
          cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app( )   
        else:
            opcao_invalida()

    except ValueError:
        opcao_invalida()


def main():
    '''Função principal que inicia o programa'''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()