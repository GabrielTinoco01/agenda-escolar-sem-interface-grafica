def abrir_menu():

    while True:

        print("==================================================")
        print("--------------------------------------------------")
        print("                     M E N U                      ")
        print("--------------------------------------------------")
        print("==================================================")

        print("1. Para adicionar uma nova tarefa")
        print("2. Para ver suas tarefas em atraso")
        print("3. Para ver os horários de aula")
        print("4. Para finalizar sua agenda")

        opcoes = input("Escolha uma opção: ")

        import os
        os.system("cls")

        if opcoes == '1':

            from tarefas import adicionar_tarefa
            adicionar_tarefa()

        elif opcoes == '2':

            from ver import ver_tarefas
            ver_tarefas()

        elif opcoes == '3':

            from horario import horario_semana
            horario_semana()

        elif opcoes == '4':

            from final import final_agenda
            final_agenda()
            break

        else:
            print("Opção inválida!")