import sqlite3
import time
import os


caminho_banco = os.path.join(os.path.dirname(__file__), "banco.db")

print(caminho_banco)

conexao = sqlite3.connect(caminho_banco)
cursor = conexao.cursor()

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def ver_tarefas():

    cursor.execute("""
    SELECT * FROM adicionar_tarefas
    """)

    tarefas = cursor.fetchall()

    if len(tarefas) == 0:
        print("Nenhuma tarefa salva.")
        return

    print("\n========================== SUAS TAREFAS ==========================\n")

    for tarefa in tarefas:

        print("Carregando tarefas...")
        time.sleep(1)

        id_tarefa = tarefa[0]
        nome_tarefa = tarefa[1]
        horario = tarefa[2]
        data = tarefa[3]

        print(f"""
ID: {id_tarefa}
Tarefa: {nome_tarefa}
Horário: {horario}
Data: {data}
""")

        print("--------------------------------------")

    print("1. Para adicionar uma nova tarefa")
    print("2. Para deletar uma tarefa")
    print("3. Para retornar ao Menu")

    alternativa = input("Escolha uma opção: ")

    if alternativa == '1':

        from tarefas import adicionar_tarefa
        limpar()
        adicionar_tarefa()

    elif alternativa == '2':

        deletar_tarefas()

    elif alternativa == '3':

        from menu import abrir_menu
        limpar()
        abrir_menu()

    else:
        print("Opção inválida!")

def deletar_tarefas():

    while True:

        deletar = input("Digite o ID da tarefa que você deseja deletar: ")

        if not deletar.isnumeric():
            print("Apenas números são válidos!")
            continue

        deletar = int(deletar)

        cursor.execute("""
        DELETE FROM adicionar_tarefas
        WHERE id = ?
        """, (deletar,))

        conexao.commit()

        if cursor.rowcount == 0:
            print("Nenhuma tarefa encontrada com esse ID.")
        else:
            print("Tarefa deletada com sucesso!")

        input("Pressione Enter para continuar")

        limpar()
        ver_tarefas()
        break
    ver_tarefas()