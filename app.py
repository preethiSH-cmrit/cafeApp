from flask import Flask


@app.route('/')
def home():
    return "welcome to cafe app";

@app.route('/login')
def login():
    return "login successful";

@app.route('/order')
def order():
    return "orders";

@app.route('/alerts')
def alert():
    return "Notification"

if __name__ =="__main__":
    app.run(debug=True)