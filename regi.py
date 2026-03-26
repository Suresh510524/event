from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        event = request.form['event']
        return f"✅ {name} registered for {event} successfully!"
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
