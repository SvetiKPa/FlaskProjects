from flask import Flask

from src.core.app_runner import create_app

app = Flask(__name__)       #создали ЭКЗ
create_app(app)     #донастроили прилож

@app.route('/')
def home_page():
    return "Welcome to Community Pulse!"

if __name__ == "__main__":
    app.run()
