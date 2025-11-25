from flask import request, jsonify
from flask_jwt_extended import jwt_required
from config.db import get_connection

# -------------------------------------
# OBTENER TODOS LOS INSUMOS
# -------------------------------------
@jwt_required()
def get_insumos():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT insumos.*, categorias.nombre AS categoria
            FROM insumos
            LEFT JOIN categorias ON categorias.id = insumos.categoria_id
        """)

        data = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(data), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al obtener insumos"}), 500


# -------------------------------------
# CREAR INSUMO
# -------------------------------------
@jwt_required()
def create_insumo():
    data = request.json

    nombre = data.get("nombre")
    descripcion = data.get("descripcion")
    cantidad = data.get("cantidad", 0)
    categoria_id = data.get("categoria_id")

    if not nombre:
        return jsonify({"error": "El nombre es obligatorio"}), 400

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO insumos (nombre, descripcion, cantidad, categoria_id)
            VALUES (%s, %s, %s, %s)
        """, (nombre, descripcion, cantidad, categoria_id))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Insumo creado con éxito"}), 201

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al crear insumo"}), 500


# -------------------------------------
# ACTUALIZAR INSUMO
# -------------------------------------
@jwt_required()
def update_insumo(id):
    data = request.json

    nombre = data.get("nombre")
    descripcion = data.get("descripcion")
    cantidad = data.get("cantidad")
    categoria_id = data.get("categoria_id")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE insumos
            SET nombre=%s, descripcion=%s, cantidad=%s, categoria_id=%s
            WHERE id=%s
        """, (nombre, descripcion, cantidad, categoria_id, id))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Insumo actualizado"}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al actualizar insumo"}), 500


# -------------------------------------
# ELIMINAR INSUMO
# -------------------------------------
@jwt_required()
def delete_insumo(id):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM insumos WHERE id=%s", (id,))
        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({"message": "Insumo eliminado"}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Error al eliminar insumo"}), 500
