from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# ---------- Database Connection ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ravuru@123",  
    database="flaskdb"
)
cursor = db.cursor(dictionary=True)



#  1. GET all users
@app.route('/ ', methods=['GET'])
def get_users():
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()
    return jsonify(result)

#  2. POST (Add a new user)
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')

    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
    db.commit()
    return jsonify({"message": "User added successfully"}), 201

# 3. PUT (Update user)
@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')

    cursor.execute("UPDATE users SET name=%s, email=%s WHERE id=%s", (name, email, id))
    db.commit()
    return jsonify({"message": "User updated successfully"})

#delete
@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    cursor.execute("DELETE FROM users WHERE id=%s", (id,))
    db.commit()
    return jsonify({"message": "User deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)
