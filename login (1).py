def login_principal():
    print("==========================================================")
    print("**********************************************************")
    print("   B E M  V I N D O  A  S U A  A G E N D A  E S C O L A R ")
    print("**********************************************************")
    print("==========================================================")

    login = "aluno123"
    senha = "aluno2026"

    while True:

        entradaLogin = input("Insiria seu nome de usuario: ")
        entradaSenha = input("Insira sua senha: ")

        if entradaLogin == login and entradaSenha == senha:

            import os
            os.system("cls")

            print("Login realizado com sucesso")
            input("Pressione Enter para continuar")

            os.system("cls")

            from menu import abrir_menu
            abrir_menu()

            break

        else:

            print("Usuario ou senha incorretos!")
            input("Aperte Enter para tentar novamente")
    

login_principal()