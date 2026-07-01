from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def login():
    message = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple hardcoded check for demonstration
        if username == "admin" and password == "password123":
            message = "🎉 Login Successful! Welcome Admin."
        else:
            message = "❌ Invalid Credentials. Try admin / password123"
            
    return render_template('login.html', message=message)

if __name__ == '__main__':
    # We must run on 0.0.0.0 so the container can accept external requests
    app.run(host='0.0.0.0', port=5000)