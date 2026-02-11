from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "Docker Compose Example Working"

@app.route("/db")
def db_connect():
    conn = mysql.connector.connect(
        database="testdb",
        user="root",
        password="root",
        host="mysql"   # 👈 docker-compose service name
    )
    return "Connected to MySQL successfully"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
