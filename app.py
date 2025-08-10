from flask import Flask, request, jsonify

# Initialize the Flask application
app = Flask(__name__)

# In-memory 'database' with updated user names and numbers.
users = {
    101: {
        "id": 101,
        "username": "cv_raman",
        "name": "C. V. Raman",
        "email": "raman@physics.in"
    },
    102: {
        "id": 102,
        "username": "s_ramanujan",
        "name": "Srinivasa Ramanujan",
        "email": "ramanujan@maths.in"
    }
}
# The next ID for a new user will be 103
next_user_id = 103

# --- API Routes ---

## GET all users
@app.route('/users', methods=['GET'])
def get_users():
    """Returns a list of all users."""
    return jsonify(list(users.values()))

## GET a single user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Returns a single user by ID."""
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

## POST (create) a new user
@app.route('/users', methods=['POST'])
def create_user():
    """Creates a new user."""
    global next_user_id
    data = request.get_json()

    if not data or not all(k in data for k in ('username', 'name', 'email')):
        return jsonify({"error": "Missing data: username, name, and email are required"}), 400

    new_user = {
        'id': next_user_id,
        'username': data['username'],
        'name': data['name'],
        'email': data['email']
    }
    
    users[next_user_id] = new_user
    next_user_id += 1
    return jsonify(new_user), 201

## PUT (update) a user by ID
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Updates an existing user's data."""
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request body"}), 400

    user = users[user_id]
    user['username'] = data.get('username', user['username'])
    user['name'] = data.get('name', user['name'])
    user['email'] = data.get('email', user['email'])
    
    return jsonify(user)

## DELETE a user by ID
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Deletes a user."""
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted successfully"}), 200
    
    return jsonify({"error": "User not found"}), 404

# Main execution block
if __name__ == '__main__':
    app.run(debug=True)