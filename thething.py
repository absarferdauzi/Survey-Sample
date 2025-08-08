from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import json

app = Flask(__name__)
CORS(app)

DATABASE = 'survey_results.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS surveys (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            answers TEXT NOT NULL,
            submission_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/submit-survey', methods=['POST'])
def submit_survey():
    if not request.is_json:
        return jsonify({"message": "Request must be JSON"}), 400

    data = request.get_json()
    answers_json = data.get('ANSWERS')
    if not answers_json:
        return jsonify({"message": "Missing 'ANSWERS' data"}), 400

    answers_string = json.dumps(answers_json)

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO surveys (answers) VALUES (?)", (answers_string,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Survey submitted successfully!"}), 200
    except Exception as e:
        print(f"Database error: {e}")
        return jsonify({"message": "Failed to submit survey", "error": str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)