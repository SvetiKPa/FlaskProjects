from flask import Flask, request

app = Flask(__name__)
#Отсутствует путь в @app.route(). Пути должны начинаться с /
# @app.route('')
# def home():
#     return "HELLO "



@app.route('/home')
def home_page():
    return "HELLO FROM OUR FIRST FLASK APP!!!"

@app.route('/products')
def get_list_of_products():
    return "LIST OF PRODUCTS"

@app.route('/user/<string:username>')
def get_user_info(username: str):
    return f"'{username}' "

@app.route('/<int:user_id>')
def get_user_by_id(user_id: int):
    return f"'{user_id}' "

@app.route('/files/<path:file_path>')
def get_file_by_path(file_path: str):
    return f"'{file_path}' "

users = {1: "Alice", 2: "Bob"}
@app.route('/user/<int:user_id>')
def show_user_profile_by_id(user_id):
    name = users.get(user_id, "User not found")
    return name

app.route('/<int:user_id>', method=['PUT'])
def update_user_profile_by_id(user_id):
    name = users.get(user_id)
    if user_id not in users:
        return f"{name} not found"
    data = request.get_json()
    new_name = data.get("name")
    users[user_id] = new_name
    return f"Updated name {new_name}, old name was {name}"


if __name__ == "__main__":
    app.run(debug=True)