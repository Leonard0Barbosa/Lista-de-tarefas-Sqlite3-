import sqlite3

#Cabeçalho para usar os recursos do Sqlite3
connection = sqlite3.connect("Lista_de_Tarefas.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarefa TEXT NOT NULL,
    status TEXT NOT NULL
)               
               """)

#Lista de tarefas pessoais inicial
tarefas = [['Estudar CS50 sobre SQL', 'PENDENTE'] , 
            ['Fazer uma lista de tarefas em sqlite3', 'PENDENTE'] , 
            ['Enfeitar meu perfil no github' , 'PENDENTE']]
    
   
cursor.execute("SELECT COUNT(*) FROM tarefas")  # Conta quantos registros existem na tabela
if cursor.fetchone()[0] == 0:  # Se o total for zero (tabela vazia):
    cursor.executemany("INSERT INTO tarefas (tarefa, status) VALUES (?, ?)", tarefas)  # Insere a lista inicial


# mostrar "bonitinho" a lista e seus elementos
def listar_tarefa():
    cursor.execute("SELECT * FROM tarefas")  # Seleciona todos os registros da tabela tarefas
    for id_tarefa, tarefa, stats in cursor.fetchall():  # Percorre cada linha retornada como tupla
        print(f'{id_tarefa}. {tarefa} - {stats}')  # Exibe os dados formatados no terminal





while True:
    print('='*8 , 'MENU', '='*8) #menu interativo
    try:
        menu = int(input('''
        [ 1 ] Adicionar tarefa
        [ 2 ] Concluir tarefa
        [ 3 ] Deletar Tarefa
        [ 4 ] Visualizar tarefas
        [ 5 ] sair
        escolha uma opção(ex: 1):  '''))
    except ValueError:
         print("Erro: digite apenas números de 1 a 5!")
         continue

    if menu == 1:
        nova_tarefa = str(input('Adicione a nova tarefa: '))
        cursor.execute("INSERT INTO tarefas (tarefa , status) VALUES(? , ?)",
        (nova_tarefa , 'PENDENTE'))
        connection.commit()
        
        
            
    if menu == 2:
        listar_tarefa()
        try:    
            id_tarefa = int(input('Digite o ID da tarefa(ex: 1):  '))
        except ValueError:
            print('Valor inválido!')
            continue
        cursor.execute("""
        UPDATE tarefas
        SET status = ?
        WHERE id = ?""",  ('CONCLUIDO', id_tarefa))
        
        if cursor.rowcount == 0:
            print("Nenhuma tarefa encontrada com esse ID.")
        else:
            print("Tarefa atualizada com sucesso!")
        connection.commit()
    


    if menu == 3:
        listar_tarefa()
        try:
            id_da_tarefa = int(input('Digite o id da tarefa: '))
        except ValueError:
            print('Valor inválido!')
            continue
        cursor.execute("""
        DELETE FROM tarefas WHERE id = ?""" , (id_da_tarefa,)
        ) 
        connection.commit()


    if menu == 4:
         listar_tarefa()
    
    if menu == 5:
        print('Saindo do programa...')
        break
    
    elif menu < 1 or menu > 5:
        print('Valor invalido!')
        break
     

connection.close()            


