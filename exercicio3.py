

import os
    



def  Cadastrar():
    print('Cadastro: ')
    usuario_valido = str(input('\nDigite um usuário: '))
    senha_valida = int(input('\nDigite uma senha: '))
    os.system('cls')

    return usuario_valido, senha_valida

def Login(usuario_valido, senha_valida):
        print('Login: ')
        usuario = str(input('\nDigite seu usuário: \n'))
        senha = int(input('\nDigite uma senha: \n'))
        if usuario == usuario_valido and senha == senha_valida:
            print('\nLogin efetuado com sucesso!\n')
        else:
            print('\nUsuário ou Senha errados!')
def main():
    usuario_cadastrado, senha_cadastrada = Cadastrar()
    
    Login(usuario_cadastrado, senha_cadastrada)


if __name__ == '__main__':
            main()