from flask import Blueprint
from controllers.insumos_controller import (
    get_insumos,
    create_insumo,
    update_insumo,
    delete_insumo
)

insumos_bp = Blueprint("insumos", __name__, url_prefix="/insumos")

insumos_bp.get("/")(get_insumos)
insumos_bp.post("/")(create_insumo)
insumos_bp.put("/<int:id>")(update_insumo)
insumos_bp.delete("/<int:id>")(delete_insumo)
