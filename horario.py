def horario_semana():

    horario_aulas = [

        ["Horário", "Segunda", "Terça", "Quarta", "Quinta", "Sexta"],

        ["07:00 - 07:50", "Matemática", "História", "Português", "Biologia", "Geografia"],

        ["7:50 - 08:40", "Artes", "Inglês", "Matemática", "Física", "Química"],

        ["08:40 - 09:30", "Educação Física", "Português", "História", "Matemática", "Biologia"],

        ["09:50 - 10:40", "Filosofia", "Geografia", "Artes", "Inglês", "Projeto de vida"],

        ["10:40 - 11:30", "Português", "Geografia", "História", "Matemática", "Biologia"],
    ]

    print("\n============== HORÁRIO DE AULAS ===================\n")

    for linha in horario_aulas:

        for item in linha:

            print(item.ljust(20), end="")

        print()

    while True:

        sair = input("\nDigite 'sair' para retornar ao menu: ")

        if sair == 'sair':

            import os
            os.system("cls")

            from menu import abrir_menu
            abrir_menu()

            break


if __name__ == "__main__":
    horario_semana()