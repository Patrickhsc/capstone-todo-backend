from flask import Flask, request, jsonify
from models import db, Todo  # Make sure the filename is models.py
import os

def create_app(database_uri='sqlite:///todos.db'):
    """Factory function to create the Flask application."""
    app = Flask(__name__)
    
    # Configure the database URI
    app.config['SQLALCHEMY_DATABASE_URI'] = database_uri
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize the database with the app
    db.init_app(app)

    # --- API ROUTES ---

    @app.route('/todos', methods=['POST'])
    def create_todo():
        """Creates a new todo item."""
        data = request.get_json()
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        new_todo = Todo(
            title=data['title'],
            description=data.get('description')
        )
        db.session.add(new_todo)
        db.session.commit()
        return jsonify(new_todo.to_dict()), 201

    @app.route('/todos', methods=['GET'])
    def get_all_todos():
        """Retrieves all todo items."""
        todos = Todo.query.all()
        return jsonify([todo.to_dict() for todo in todos]), 200

    @app.route('/todos/<int:todo_id>', methods=['GET'])
    def get_todo_by_id(todo_id):
        """Retrieves a single todo item by its ID."""
        todo = Todo.query.get(todo_id)
        if todo is None:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify(todo.to_dict()), 200

    @app.route('/todos/<int:todo_id>', methods=['PUT'])
    def update_todo(todo_id):
        """Updates an existing todo item."""
        todo = Todo.query.get(todo_id)
        if todo is None:
            return jsonify({'error': 'Todo not found'}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid data'}), 400

        todo.title = data.get('title', todo.title)
        todo.description = data.get('description', todo.description)
        todo.is_completed = data.get('is_completed', todo.is_completed)
        
        db.session.commit()
        return jsonify(todo.to_dict()), 200

    @app.route('/todos/<int:todo_id>', methods=['DELETE'])
    def delete_todo(todo_id):
        """Deletes a todo item."""
        todo = Todo.query.get(todo_id)
        if todo is None:
            return jsonify({'error': 'Todo not found'}), 404
        
        db.session.delete(todo)
        db.session.commit()
        return jsonify({'message': f'Todo with ID {todo_id} has been deleted.'}), 200

    return app

# --- THIS IS THE CRITICAL PART THAT WAS MISSING ---
# It MUST be at the bottom and have NO indentation.
if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        # This will create the database file and tables if they don't exist
        db.create_all()
    # This command starts the web server
    app.run(debug=True)