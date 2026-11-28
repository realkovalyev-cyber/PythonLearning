def add_task(task_list, title):
    if not title:
        return
    else:
        task_list.append({"title": title, "is_done": False})


def delete_task(task_list, task_index):
    deleted_task = task_list.pop(task_index)
    return deleted_task


def mark_task_done(task_list, task_index):
    if task_list[task_index]["is_done"]:
        return task_list[task_index]  # Возвращаем задачу без изменений, если она уже выполнена
    task = task_list[task_index]
    task["is_done"] = True
    return task
