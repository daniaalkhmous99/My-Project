from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('recommendations.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS items
                 (keyword TEXT, recommendation TEXT)''')
    c.executemany('INSERT OR IGNORE INTO items VALUES (?,?)', [
        ('hot', 'Summer'),
        ('cold', 'Winter'),
        ('rain', 'Autumn'),
        ('snow', 'Winter'),
        ('sunny', 'Spring')
    ])
    conn.commit()
    conn.close()

HTML = '''
<!DOCTYPE html>
<html>
<head><title>Recommendation System</title></head>
<body>
<h1>Recommendation System</h1>
<form method="POST">
    <input type="text" name="user_input" placeholder="Enter keyword">
    <button type="submit">Get Recommendation</button>
</form>
{% if result %}
<h2>Recommendation: {{ result }}</h2>
{% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        user_input = request.form['user_input'].lower()
        conn = sqlite3.connect('recommendations.db')
        c = conn.cursor()
        c.execute('SELECT recommendation FROM items WHERE keyword=?', (user_input,))
        row = c.fetchone()
        conn.close()
        result = row[0] if row else "No recommendation found"
    return render_template_string(HTML, result=result)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
