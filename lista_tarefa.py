def lista_tarefa():
    tarefa = str(input("Que tarefa deseja introduzir?\n"))
    tarefas = []
    tarefas.append(tarefa)
    print(f"Lista de tarefas📝:\n{tarefa}.")
    mais = str(input("Deseja acrescentar mais tarefas? (S/N): ").upper())
    if mais == "S":
        while True:
            tarefa = str(input("Que tarefa deseja introduzir?\n"))
            tarefas.append(tarefa)
            print(f"Lista de tarefas📝:\n{', '.join(tarefas)}.")
            mais = str(input("Deseja acrescentar mais tarefas? (S/N): ").upper())
            if mais == "N":
                break
            
lista_tarefa()