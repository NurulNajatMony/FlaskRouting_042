from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['nm']
        return f"<h1>Halo {user}, Anda berhasil login!</h1><a href='/login'>Kembali</a>"
    
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)