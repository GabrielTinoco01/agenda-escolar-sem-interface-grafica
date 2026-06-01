import msvcrt


def ler_senha():
    senha = ""

    while True:
        tecla = msvcrt.getwch()

        if tecla == "\r":
            print()
            break

        elif tecla == "\b":
            if len(senha) > 0:
                senha = senha[:-1]
                print("\b \b", end="", flush=True)

        else:
            senha += tecla
            print("*", end="", flush=True)

    return senha


def login_principal():

    print("====================================================")
    print("****************************************************")
    print("  B E M  V I N D O  A  S U A  A G E N D A  E S C O L A R ")
    print("****************************************************")
    print("====================================================")

    login = "aluno123"
    senha = "aluno2026"

    while True:

        entradaLogin = input("Insira seu nome de usuario: ")

        print("Insira sua senha: ", end="", flush=True)
        entradaSenha = ler_senha()

        if entradaLogin == login and entradaSenha == senha:

            import os
            from menu import abrir_menu

            os.system("cls")

            print("Login realizado com sucesso")
            input("Pressione Enter para continuar")

            os.system("cls")

            abrir_menu()

            break

        else:
            print("Usuário ou senha incorretos!")


login_principal()
