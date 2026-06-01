import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS adicionar_tarefas (
               id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               tarefas TEXT NOT NULL,
               hora TEXT NOT NULL, 
               data TEXT NOT NULL
               )     """)


# cursor.execute("""INSERT INTO adicionar_tarefas
#                  (tarefas, hora, data) VALUES
#                   ('Provão', '14:15', '24/07') """)

#deleta um item da tabela
cursor.execute("""DELETE FROM adicionar_tarefas WHERE id IN (3,4,6)""")

#atualiza um item da tabela 
cursor.execute("""UPDATE adicionar_tarefas SET hora = '11:45'
               WHERE id = 1""")

#seleciona os itens da tabela
cursor.execute("""SELECT tarefas,hora,data FROM adicionar_tarefas """)

tarefas = cursor.fetchall()

for tarefa in tarefas:
    tarefas, hora, data = tarefa

    print(f"""Suas tarefas salvas do dia {data} são:
tarefas: {tarefas}
hora: {hora} """)

    print("\n")

conexao.commit()