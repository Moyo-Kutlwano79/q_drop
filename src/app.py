from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/inbox')
def inbox():
    return render_template('inbox.html')

@app.route('/library')
def library():
    return render_template('library.html')

@app.route('/qdrop')
def qdrop():
    return render_template('qdrop.html')

@app.route('/posts')
def posts():
    return render_template('posts.html')

@app.route('/classroom')
def classroom():
    return render_template('class.html')

if __name__ == '__main__':
    app.run(debug=True)





