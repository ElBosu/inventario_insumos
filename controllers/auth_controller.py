from flask import request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token
from config.db import get_connection

bcrypt = Bcrypt()

# --------------------------
# REGISTRO DE USUARIO
# --------------------------
def register_user():
    data = request.json

    nombre = data.get("nombre")
    email = data.get("email")
    password = data.get("password")

    if not nombre or not email or not password:
        return jsonify({"error": "Datos incompletos"}), 400

    hashed = bcrypt.generate_password_hash(password).decode("utf-8")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO usuarios (nombre, email, password_hash)
            VALUES (%s, %s, %s)
        """, (nombre, email, hashed))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Usuario registrado con éxito"}), 201

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al registrar usuario"}), 500


# --------------------------
# LOGIN DE USUARIO
# --------------------------
def login_user():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Credenciales incompletas"}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if not user:
            return jsonify({"error": "Usuario no encontrado"}), 404

        if not bcrypt.check_password_hash(user["password_hash"], password):
            return jsonify({"error": "Contraseña incorrecta"}), 401

        # SOLUCIÓN: identity debe ser STRING
        token = create_access_token(identity=str(user["id"]))

        return jsonify({"message": "Login exitoso", "token": token}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error en el login"}), 500
