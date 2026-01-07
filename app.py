from flask import Flask,url_for,redirect,render_template,request
from flask_sqlalchemy import SQLAlchemy 

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description=db.Column(db.String(500),nullable=False)
    title = db.Column(db.String(100), nullable=False)
    workprogress=db.Column(db.Integer)
    taskpriority=db.Column(db.Integer)

@app.route("/",methods=["GET","POST"])
def hello_world():
    if request.method=="POST":
        title=request.form['title']
        description=request.form['description']
        taskpriority=request.form['priority']
        taskpriority=int(taskpriority)
        workprogress=1
        todo=Todo(title=title,description=description,workprogress=workprogress,taskpriority=taskpriority)
        db.session.add(todo)
        db.session.commit()
        return redirect(url_for('hello_world'))
    alltodo=Todo.query.all()
    return render_template("index.html",alltodo=alltodo)

@app.route("/delete/<int:id>")
def delete(id):
    todo = Todo.query.get(id)
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('hello_world'))

@app.route("/update/<int:id>",methods=["GET","POST"])
def update(id):
    if request.method=="POST":
        title=request.form["title"]
        description=request.form['description']
        todo = Todo.query.get(id)
        todo.title=title
        todo.description=description
        db.session.add(todo)
        db.session.commit()
        return redirect(url_for("hello_world"))
    todo = Todo.query.get(id)
    return render_template("update.html",todo=todo)

@app.route("/task/<int:id>")
def workpgs(id):
    todo=Todo.query.get(id)
    if todo.workprogress<=3:
        todo.workprogress+=1
    db.session.commit()
    return redirect(url_for('hello_world')) 

@app.route("/taskpriority/<int:id>")
def taskpriority(id):
    todo=Todo.query.get(id)
    if todo.taskpriority<=3:
        todo.taskpriority+=1
    db.session.commit()
    return redirect(url_for('hello_world'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # ✅ create table once
    app.run(debug=True)