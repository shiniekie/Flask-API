from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_bcrypt import Bcrypt

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '12345jhcsc'
app.config['MYSQL_DB'] = 'flask_api'

mysql = MySQL(app)
bcrypt = Bcrypt(app)

@app.route('/')
def home():
    return "Flask is working!"

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()

    username = data['username']
    password = bcrypt.generate_password_hash(data['password']).decode('utf-8')

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users(username, password) VALUES(%s,%s)", (username, password))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "User registered successfully"})
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()

    username = data['username']
    password = data['password']

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE username=%s", (username,))
    user = cur.fetchone()
    cur.close()

    if user and bcrypt.check_password_hash(user[2], password):
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"})

@app.route('/api/logout', methods=['POST'])
def logout():
    return jsonify({"message": "Logged out successfully"})       

@app.route('/api/account', methods=['POST'])
def create_account():
    data = request.get_json()

    site = data['site']
    username = data['username']
    password = data['password']

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO accounts(site, username, password) VALUES(%s,%s,%s)",
        (site, username, password)
    )
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Account created"})      
@app.route('/api/account', methods=['GET'])
def get_accounts():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM accounts")
    data = cur.fetchall()
    cur.close()

    return jsonify(data)

@app.route('/api/account/<int:id>', methods=['GET'])
def get_account(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM accounts WHERE id=%s", (id,))
    data = cur.fetchone()
    cur.close()

    return jsonify(data)
@app.route('/api/account', methods=['PUT'])
def update_account():
    data = request.get_json()

    id = data['id']
    site = data['site']
    username = data['username']
    password = data['password']

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE accounts
        SET site=%s, username=%s, password=%s
        WHERE id=%s
    """, (site, username, password, id))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Account updated"})

@app.route('/api/account', methods=['DELETE'])
def delete_account():
    data = request.get_json()
    id = data['id']

    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM accounts WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Account deleted"})

     
if __name__ == '__main__':
    app.run(port=5100, debug=True)