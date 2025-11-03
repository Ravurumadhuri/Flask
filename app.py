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
@app.route('/users', methods=['GET'])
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
#patch (Update partial fields)
@app.route('/users/<int:id>', methods=['PATCH'])
def patch_user(id):
    data = request.get_json()
    fields = []
    values = []

    # Build dynamic query only for provided fields
    for key, value in data.items():
        fields.append(f"{key}=%s")
        values.append(value)

    if not fields:
        return jsonify({"message": "No fields to update"}), 400

    query = f"UPDATE users SET {', '.join(fields)} WHERE id=%s"
    values.append(id)
    cursor.execute(query, tuple(values))
    db.commit()

    return jsonify({"message": "User partially updated successfully"})


if __name__ == '__main__':
    app.run(debug=True)
