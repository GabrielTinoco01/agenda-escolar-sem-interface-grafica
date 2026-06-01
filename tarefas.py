import sqlite3
import os
from datetime import datetime

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()


def adicionar_tarefa():

    while True:

        nova_tarefa = input(
            "Insira quais tarefas você deseja salvar (ou 'sair' para voltar): "
        )

        if nova_tarefa.lower() == "sair":

            from menu import abrir_menu

            os.system("cls")
            abrir_menu()
            break

        novo_horario = input("Horário (HH:MM): ")

        try:
            datetime.strptime(novo_horario, "%H:%M")

        except ValueError:
            print(
                "Horário inválido! Use o formato HH:MM e horário de 00:00 até 23:59."
            )
            continue

        nova_data = input("Data (DD/MM/AA): ")

        try:
            data_obj = datetime.strptime(nova_data, "%d/%m/%y")

            if data_obj.year != 2026:
                print("Apenas o ano de 2026 é válido.")
                continue

        except ValueError:
            print("Data inválida! Use o formato DD/MM/AA.")
            continue

        # BANCO DE DADOS
        cursor.execute(
            """
            INSERT INTO adicionar_tarefas
            (tarefas, hora, data)
            VALUES (?, ?, ?)
            """,
            (nova_tarefa, novo_horario, nova_data),
        )

        conexao.commit()

        print(
            f"""\nSuas tarefas adicionadas foram:

Tarefa: {nova_tarefa}

Para o dia {nova_data}

Às {novo_horario} horas"""
        )

        # PARTE DAS OPÇÕES
        print("\n")
        print("1. Para adicionar uma nova tarefa")
        print("2. Para Ver suas tarefas salvas")
        print("3. Para voltar ao menu")

        opcoes = input("Escolha uma opção: ")

        if opcoes == "1":
            os.system("cls")
            adicionar_tarefa()

        if opcoes == "2":

            from ver import ver_tarefas

            os.system("cls")
            ver_tarefas()

        if opcoes == "3":

            from menu import abrir_menu

            os.system("cls")
            abrir_menu()
            break