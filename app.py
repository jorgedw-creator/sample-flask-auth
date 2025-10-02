from flask import Flask , request, jsonify
from models.user import User
from database import db
from flask_login import LoginManager , login_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = "your_secret_key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

login_manager = LoginManager()
db.init_app(app)
# Agora que o db está pronto, importe os modelos
login_manager.init_app(app)
# View login
login_manager.login_view = 'login'
# Session <- conexão ativa

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

@app.route('/login', methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    # Print de depuração
    print(f"Recebido: {username=} {password}")

    if username and password:
        #login
        user = User.query.filter_by(username=username).first()
        print(f"Encontrado: {user=} {user.password if user else 'Usuário não encontrado'}")
        if user and check_password_hash(user.password, password):
            login_user(user)
            print(current_user.is_authenticated)
            return jsonify({"message": "Autenticação realizada com sucesso"})

    return jsonify({"message": "Credenciais inválidas"}), 400

@app.route("/hello-world", methods=["GET"])
def hello_world():
    return "Hello world"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


    
