from flask import Blueprint
from controllers.categorias_controller import (
    get_categorias,
    create_categoria,
    update_categoria,
    delete_categoria
)

categorias_bp = Blueprint("categorias", __name__, url_prefix="/categorias")

categorias_bp.get("/")(get_categorias)
categorias_bp.post("/")(create_categoria)
categorias_bp.put("/<int:id>")(update_categoria)
categorias_bp.delete("/<int:id>")(delete_categoria)
