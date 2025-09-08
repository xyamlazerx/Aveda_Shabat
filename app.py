from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary in-memory storage (later switch to SQLite or DB)
lost_items = []

@app.route('/')
def home():
# Get last 5 reported items (most recent first)
    last_items = lost_items[-5:][::-1]  # last 5 items reversed to show newest first
    return render_template("index.html", last_items=last_items)
    
@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        item = {
            "item_name": request.form['item_name'],
            "location": request.form['location'],
            "description": request.form['description'],
            "type": request.form['type'],
            "date": request.form['date'],
            "contact": request.form['contact']
        }
        lost_items.append(item)
        return redirect(url_for('home'))  # after submit → go home
    return render_template("report.html")

@app.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    if request.method == 'POST':
        query = request.form.get('query', '').lower()
        item_type = request.form.get('type', '')

        # חיפוש משולב
        results = [
            item for item in lost_items
            if (not query or query in item["item_name"].lower())
            and (not item_type or item["type"] == item_type)
        ]

    return render_template("search.html", results=results)

if __name__ == '__main__':
    app.run(debug=True)
