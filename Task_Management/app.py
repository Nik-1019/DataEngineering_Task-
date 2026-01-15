from flask import Flask, render_template, request, redirect, url_for, flash
from services.task_manager import TaskManager
from models.task import Task
from utils.validators import validate_not_empty, validate_priority

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

manager = TaskManager()

@app.route('/')
def index():
    tasks = manager.list_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        due_date = request.form.get('due_date')
        hour = request.form.get('hour')
        minute = request.form.get('minute')
        ampm = request.form.get('ampm')
        priority = request.form.get('priority')
        
        if not validate_not_empty(title):
            flash('Title cannot be empty', 'error')
            return redirect(url_for('add_task'))
        
        if not validate_priority(priority):
            flash('Invalid priority', 'error')
            return redirect(url_for('add_task'))
        
        due_time = None
        if hour and minute and ampm:
            h = int(hour)
            m = int(minute)
            if ampm == 'PM' and h != 12:
                h += 12
            elif ampm == 'AM' and h == 12:
                h = 0
            due_time = f"{h:02d}:{m:02d}"
        
        due_datetime = f"{due_date} {due_time}" if due_date and due_time else due_date
        task = Task(title, description, due_datetime, priority)
        if manager.add_task(task):
            flash('Task added successfully!', 'success')
        else:
            flash('Failed to add task', 'error')
        return redirect(url_for('index'))
    
    return render_template('add_task.html')

@app.route('/update/<int:task_id>', methods=['GET', 'POST'])
def update_task(task_id):
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        due_date = request.form.get('due_date')
        hour = request.form.get('hour')
        minute = request.form.get('minute')
        ampm = request.form.get('ampm')
        priority = request.form.get('priority')
        
        if not validate_not_empty(title) or not validate_priority(priority):
            flash('Invalid input', 'error')
            return redirect(url_for('update_task', task_id=task_id))
        
        due_time = None
        if hour and minute and ampm:
            h = int(hour)
            m = int(minute)
            if ampm == 'PM' and h != 12:
                h += 12
            elif ampm == 'AM' and h == 12:
                h = 0
            due_time = f"{h:02d}:{m:02d}"
        
        due_datetime = f"{due_date} {due_time}" if due_date and due_time else due_date
        if manager.update_task(task_id, title, description, due_datetime, priority):
            flash('Task updated successfully!', 'success')
        else:
            flash('Failed to update task', 'error')
        return redirect(url_for('index'))
    
    tasks = manager.list_tasks()
    task = next((t for t in tasks if t['task_id'] == task_id), None)
    return render_template('update_task.html', task=task)

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    tasks = manager.list_tasks()
    task = next((t for t in tasks if t['task_id'] == task_id), None)
    if task:
        new_status = 'Pending' if task['status'] == 'Completed' else 'Completed'
        if manager.update_status(task_id, new_status):
            return redirect(url_for('index'))
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    if manager.delete_task(task_id):
        flash('Task deleted successfully!', 'success')
    else:
        flash('Failed to delete task', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
