# from flask import Blueprint,redirect,url_for,session,render_template,request
# from app import db
# from app.models import Task

# task_bp = Blueprint('tasks',__name__)

# @task_bp.route("/",methods=["POST",'GET'])
# def view_task():
#   if "user" not in session:
#     return render_template("auth.login")

#   task = Task.query.all()
#   return render_template("tasks.html")

# @task_bp.route("/add",methods=["POST"])
# def add_task():
#   if "user" not in session:
#     return redirect(url_for("auth.login"))
#   title = request.form.get("tilte")
#   if title:
#     new_title = Task(title = title ,status = "Pending")
#     db.session.add(new_title)
#     db.session.commit()
#   return redirect(url_for("tasks.view_task")) 

# @task_bp.route("/toggle/<int:task_id>",methods=["POST"])
# def view_toggle(task_id):
#   task = Task.query.get(task_id)
#   if task:
#     if task.status == "Pending":
#       task.status = "Working"
#     elif task.status == "Working":
#       task.status = "Done"
#     else:
#       task.status = "Pending"
#     db.session.commit()
#   return redirect(url_for("tasks.view_tasks"))
# def flatten_list(lst):
#   n = []
#   for i in lst:
#     if isinstance(i,list):
#       n.extend(flatten_list(i))
#     else:
#       n.append(i)
#   return n

# print(flatten_list([1,[2,[3,4],5]]))


