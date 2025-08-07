from manager.task_manager import TaskManager

class CLI:
    def __init__(self):
        self.manager = TaskManager()
        self.manager.load()

    def run(self):
        while True:
            print("\n1. Agregar tarea\n2. Completar tarea\n3. Listar tareas\n4. Guardar y salir")
            option = input("Selecciona una opción: ")

            if option == "1":
                title = input("Título: ")
                priority = int(input("Prioridad (1-5): "))
                self.manager.add_task(title, priority)

            elif option == "2":
                task_id = input("ID de la tarea a completar: ")
                if self.manager.complete_task(task_id):
                    print("Tarea completada.")
                else:
                    print("Tarea no encontrada.")

            elif option == "3":
                criterio = input("Ordenar por (priority, date, completed): ")
                tasks = self.manager.list_tasks(criterio)
                for t in tasks:
                    status = "✔" if t.completed else "✘"
                    print(f"{t.id[:6]} | {t.title} | P: {t.priority} | {t.created_at.date()} | {status}")

            elif option == "4":
                self.manager.save()
                print("Guardado. Saliendo...")
                break
            else:
                print("Opción inválida.")
