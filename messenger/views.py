from django.shortcuts import render, redirect
from .forms import RegisterForm, MessageForm
from django.utils import timezone

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]

            request.session["username"] = username
            request.session["messages"] = []

            return redirect("chat")
    else:
        form = RegisterForm()

    return render(request, "messenger/register.html", {"form": form})

def chat_view(request):
    username = request.session.get("username")
    if not username:
        return redirect("register")

    messages = request.session.get("messages", [])
    archived = request.session.get("archived", [])

    date_filter = request.GET.get("date")
    if date_filter:
        messages = [m for m in messages if m["date"] == date_filter]

    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data["message"]

            messages.append({
                "id": len(messages),
                "user": username,
                "text": message,
                "date": timezone.now().strftime("%Y-%m-%d"),
                "time": timezone.now().strftime("%H:%M:%S"),
            })

            request.session["messages"] = messages
            request.session["success"] = "Message sent successfully!"
            return redirect("chat")
    else:
        form = MessageForm()

    success = request.session.pop("success", None)

    return render(request, "messenger/chat.html", {
        "form": form,
        "username": username,
        "messages": messages,
        "archived": archived,
        "success": success
    })

def edit_message(request, msg_id):
    messages = request.session.get("messages", [])

    for msg in messages:
        if msg["id"] == msg_id:
            if request.method == "POST":
                msg["text"] = request.POST.get("message")
                request.session["messages"] = messages
                request.session["success"] = "Message edited successfully!"
                return redirect("chat")

            return render(request, "messenger/edit.html", {"msg": msg})

    return redirect("chat")

def delete_message(request, msg_id):
    messages = request.session.get("messages", [])
    archived = request.session.get("archived", [])

    for msg in messages:
        if msg["id"] == msg_id:
            archived.append(msg)
            messages.remove(msg)
            break

    request.session["messages"] = messages
    request.session["archived"] = archived
    request.session["success"] = "Message moved to archive!"

    return redirect("chat")

def restore_message(request, msg_id):
    messages = request.session.get("messages", [])
    archived = request.session.get("archived", [])

    for msg in archived:
        if msg["id"] == msg_id:
            messages.append(msg)
            archived.remove(msg)
            break

    request.session["messages"] = messages
    request.session["archived"] = archived
    request.session["success"] = "Message restored successfully!"

    return redirect("chat")

# Create your views here.
