from database.db import get_connection, init_database

class TaskManager:
    def __init__(self):
        init_database()

    def add_task(self, task):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            INSERT INTO tasks (title, description, due_date, priority, status)
            VALUES (?, ?, ?, ?, ?)
            """

            cursor.execute(query, (
                task.title,
                task.description,
                task.due_datetime,
                task.priority,
                task.status
            ))

            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding task: {e}")
            return False

    def list_tasks(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM tasks")
            rows = cursor.fetchall()

            cursor.close()
            conn.close()

            tasks = []
            for row in rows:
                tasks.append({
                    'task_id': row[0],
                    'title': row[1],
                    'description': row[2],
                    'due_date': row[3],
                    'priority': row[4],
                    'status': row[5],
                    'created_at': row[6]
                })

            return tasks
        except Exception as e:
            print(f"Error listing tasks: {e}")
            return []

    def update_task(self, task_id, title, description, due_date, priority):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            UPDATE tasks
            SET title=?, description=?, due_date=?, priority=?
            WHERE task_id=?
            """

            cursor.execute(query, (title, description, due_date, priority, task_id))

            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating task: {e}")
            return False

    def update_status(self, task_id, status):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE tasks SET status=? WHERE task_id=?",
                (status, task_id)
            )

            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating task status: {e}")
            return False

    def mark_completed(self, task_id):
        return self.update_status(task_id, "Completed")

    def delete_task(self, task_id):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("DELETE FROM tasks WHERE task_id=?", (task_id,))
            conn.commit()

            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting task: {e}")
            return False
