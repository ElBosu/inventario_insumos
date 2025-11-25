from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")

jwt = JWTManager(app)

# Rutas
from routes.auth_routes import auth_bp
from routes.categorias_routes import categorias_bp
from routes.insumos_routes import insumos_bp

app.register_blueprint(auth_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(insumos_bp)

if __name__ == "__main__":
    app.run(debug=True)
