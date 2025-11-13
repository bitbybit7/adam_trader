"""
Simple Demo Flask Application
This demonstrates Claude Code's capabilities with a simple interactive web app.
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random

app = Flask(__name__)

# Simple in-memory storage for demo purposes
tasks = []
visit_count = 0


@app.route('/')
def home():
    """Home page with welcome message and navigation"""
    global visit_count
    visit_count += 1

    return render_template('demo_home.html', visit_count=visit_count)


@app.route('/calculator')
def calculator():
    """Simple calculator page"""
    return render_template('demo_calculator.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    """Handle calculator operations"""
    try:
        data = request.get_json()
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        operation = data.get('operation', 'add')

        result = None
        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 != 0:
                result = num1 / num2
            else:
                return jsonify({'error': 'Cannot divide by zero'}), 400

        return jsonify({
            'result': result,
            'operation': operation,
            'num1': num1,
            'num2': num2
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/tasks')
def task_list():
    """Simple task list page"""
    return render_template('demo_tasks.html', tasks=tasks)


@app.route('/api/tasks', methods=['GET', 'POST', 'DELETE'])
def manage_tasks():
    """API endpoint for task management"""
    global tasks

    if request.method == 'GET':
        return jsonify({'tasks': tasks})

    elif request.method == 'POST':
        data = request.get_json()
        task_text = data.get('task', '').strip()

        if task_text:
            task = {
                'id': len(tasks) + 1,
                'text': task_text,
                'completed': False,
                'created_at': datetime.now().isoformat()
            }
            tasks.append(task)
            return jsonify({'success': True, 'task': task})
        else:
            return jsonify({'error': 'Task text is required'}), 400

    elif request.method == 'DELETE':
        task_id = request.args.get('id', type=int)
        tasks[:] = [t for t in tasks if t['id'] != task_id]
        return jsonify({'success': True})


@app.route('/api/tasks/<int:task_id>/toggle', methods=['POST'])
def toggle_task(task_id):
    """Toggle task completion status"""
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            return jsonify({'success': True, 'task': task})

    return jsonify({'error': 'Task not found'}), 404


@app.route('/random')
def random_page():
    """Page that generates random numbers and quotes"""
    quotes = [
        "Code is like humor. When you have to explain it, it's bad.",
        "First, solve the problem. Then, write the code.",
        "Programming isn't about what you know; it's about what you can figure out.",
        "The best error message is the one that never shows up.",
        "Clean code always looks like it was written by someone who cares."
    ]

    random_number = random.randint(1, 100)
    random_quote = random.choice(quotes)

    return render_template('demo_random.html',
                         random_number=random_number,
                         random_quote=random_quote)


@app.route('/api/info')
def api_info():
    """API endpoint returning system info"""
    return jsonify({
        'app_name': 'Claude Code Demo App',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat(),
        'visit_count': visit_count,
        'total_tasks': len(tasks),
        'completed_tasks': len([t for t in tasks if t.get('completed', False)])
    })


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Claude Code Demo App Starting...")
    print("=" * 60)
    print("Visit: http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
