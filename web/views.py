from django.shortcuts import render, redirect,get_object_or_404
from .models import Todo

# both update and insert 
def FetchTodo(request):
    if request.method == "POST":
        title = request.POST.get("title")
        todo_id = request.POST.get("todo_id")  

        if todo_id: 
            todo = get_object_or_404(Todo, id=todo_id)
            todo.title = title
            todo.save()
        else: 
            if title:
                Todo.objects.create(title=title)

        return redirect("todo")

    todos = Todo.objects.all().order_by("-id")
    return render(request, "index.html", {"todos": todos})


def deleteTodo(request, todo_id):
    Todo.objects.filter(id=todo_id).delete()
    return redirect("todo")


