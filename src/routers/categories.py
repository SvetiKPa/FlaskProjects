from flask import Blueprint
from typing import Any

categories_bp = Blueprint("categories", __name__, url_prefix='/categories')


# CRUD

# R
@categories_bp.route('', methods=["GET"])
def list_of_categories() -> list[dict[str, Any]]:
    return [
        {
            "id": 1,
            "name": "Category 1"
        },
        {
            "id": 2,
            "name": "Category 2"
        },
        {
            "id": 3,
            "name": "Category 3"
        }
    ]

@categories_bp.route('/create', methods=["POST"])
def create_category() -> str:
    return "New Category was created"

@categories_bp.route('/<int:category_id>', methods=["GET"])
def get_category_by_id(category_id: int) -> dict[str, Any]:
    return {
        "id": category_id,
        "name": f"Category {category_id}"
    }


# U
@categories_bp.route('/<int:category_id>/update', methods=["PUT", "PATCH"])
def update_category(category_id: int) -> str:
    return f"Category with ID {category_id} was updated. Congrats!"


# D
@categories_bp.route('/<int:category_id>/delete', methods=["DELETE"])
def delete_category(category_id: int) -> str:
    return f"Category with ID {category_id} was deleted successfully. Congrats!"


