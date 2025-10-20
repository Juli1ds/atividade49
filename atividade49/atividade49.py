# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.
quantidade = int(input("Digite a quantidade de tarefas você precisa fazer hoje? "))
for i in range(1, quantidade+1):
    print(f"Tarefa {i} concluída")