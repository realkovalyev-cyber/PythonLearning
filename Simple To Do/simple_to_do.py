from ui import Action
from rich.console import Console
from ui import add_task_ui, delete_task_ui, mark_task_done_ui, show_all_tasks_ui, show_done_tasks_ui, show_not_done_tasks_ui, show_menu_ui


is_running = True
tasks = [] 
console = Console()


def exit_program(task_list):
    global is_running
    if not task_list:
        console.print("[yellow]Список задач пуст. Выход из программы.[/yellow]")
    else:
        console.print("[yellow]Выход из программы. Все несохраненные данные будут потеряны.[/yellow]")
    is_running = False


ACTIONS = {
    Action.ADD_TASK: add_task_ui,
    Action.MARK_DONE: mark_task_done_ui,
    Action.DELETE_TASK: delete_task_ui,
    Action.SHOW_ALL_TASKS: show_all_tasks_ui,
    Action.SHOW_DONE_TASKS: show_done_tasks_ui,
    Action.SHOW_NOT_DONE_TASKS: show_not_done_tasks_ui,
    Action.EXIT: exit_program
}

try:
    while is_running:
        choice = show_menu_ui()

        if choice is None:  # Пользователь нажал Ctrl+C
            console.print("[red]Выход по Ctrl+C.[/red]")
            is_running = False

        elif choice in ACTIONS:
            ACTIONS[choice](tasks)

        else:
            console.print("[red]Некорректный выбор действия.[/red]")

except KeyboardInterrupt:
    console.print("[red]Выход по Ctrl+C.[/red]")
