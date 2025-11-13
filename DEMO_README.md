# Claude Code Demo App

A simple Flask web application created to demonstrate Claude Code's capabilities!

## Features

This demo app includes:

1. **Calculator** - Perform basic math operations (add, subtract, multiply, divide)
2. **Task List** - Create, complete, and delete tasks
3. **Random Generator** - Generate random numbers and programming quotes
4. **API Endpoints** - RESTful API for programmatic access

## Quick Start

### Prerequisites

Make sure you have Python 3 and Flask installed. Flask is already in the requirements:

```bash
pip install -r requirements/requirements.txt
```

### Running the App

Simply run:

```bash
python demo_app.py
```

The app will start on `http://localhost:5000`

### Accessing the App

Open your web browser and navigate to:
```
http://localhost:5000
```

## What This Demonstrates

This simple app showcases Claude Code's ability to:

- Create a full-stack web application from scratch
- Design responsive HTML/CSS interfaces
- Implement interactive JavaScript features
- Build RESTful API endpoints
- Handle form submissions and data management
- Write clean, well-structured code with proper documentation

## API Endpoints

The app exposes several API endpoints:

- `GET /api/info` - Get system information
- `GET /api/tasks` - Get all tasks
- `POST /api/tasks` - Create a new task
- `DELETE /api/tasks?id=<id>` - Delete a task
- `POST /api/tasks/<id>/toggle` - Toggle task completion
- `POST /calculate` - Perform calculations

## Project Structure

```
demo_app.py                    # Main Flask application
templates/
  ├── demo_home.html          # Home page
  ├── demo_calculator.html    # Calculator interface
  ├── demo_tasks.html         # Task list interface
  └── demo_random.html        # Random generator interface
```

## Technologies Used

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Design**: Modern gradient design with responsive layout

## Notes

- This is a demo application with in-memory storage (data resets on restart)
- For production use, you would want to add a database (SQLite, PostgreSQL, etc.)
- The app runs in debug mode for development purposes

---

Created by Claude Code to demonstrate AI-assisted development capabilities!
