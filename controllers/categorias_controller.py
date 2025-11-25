from flask import request, jsonify
from flask_jwt_extended import jwt_required
from config.db import get_connection

# --------------------------
# OBTENER TODAS LAS CATEGORÍAS
# --------------------------
@jwt_required()
def get_categorias():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM categorias")
        data = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(data), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al obtener categorías"}), 500


# --------------------------
# CREAR CATEGORÍA
# --------------------------
@jwt_required()
def create_categoria():
    data = request.json

    nombre = data.get("nombre")
    descripcion = data.get("descripcion")

    if not nombre:
        return jsonify({"error": "El nombre es obligatorio"}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO categorias (nombre, descripcion)
            VALUES (%s, %s)
        """, (nombre, descripcion))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Categoría creada con éxito"}), 201

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al crear categoría"}), 500


# --------------------------
# ACTUALIZAR CATEGORÍA
# --------------------------
@jwt_required()
def update_categoria(id):
    data = request.json

    nombre = data.get("nombre")
    descripcion = data.get("descripcion")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE categorias
            SET nombre=%s, descripcion=%s
            WHERE id=%s
        """, (nombre, descripcion, id))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Categoría actualizada"}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al actualizar categoría"}), 500


# --------------------------
# ELIMINAR CATEGORÍA
# --------------------------
@jwt_required()
def delete_categoria(id):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM categorias WHERE id=%s", (id,))
        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({"message": "Categoría eliminada"}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al eliminar categoría"}), 500
