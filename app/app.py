
from flask import Flask, jsonify, request, abort
from app.storage import UserStorage
from app.schemas import validate_post, validate_put, validate_patch

def create_app():
    app = Flask(__name__)
    storage = UserStorage()

    @app.get("/users")
    def get_users():
        return jsonify(storage.get_all()), 200

    @app.get("/users/<int:user_id>")
    def get_user(user_id: int):
        user = storage.get(user_id)
        if not user:
            abort(400)
        return jsonify(user), 200

    @app.post("/users")
    def create_user():
        data = request.get_json()
        if not validate_post(data):
            abort(400)
        user = storage.create(data["name"], data["lastname"])
        return jsonify(user), 201

    @app.patch("/users/<int:user_id>")
    def patch_user(user_id: int):
        data = request.get_json()
        if not validate_patch(data):
            abort(400)
        if not storage.patch(user_id, data):
            abort(400)
        return "", 204

    @app.put("/users/<int:user_id>")
    def put_user(user_id: int):
        data = request.get_json()
        if not validate_put(data):
            abort(400)
        storage.put(user_id, data["name"], data["lastname"])
        return "", 204

    @app.delete("/users/<int:user_id>")
    def delete_user(user_id: int):
        if not storage.delete(user_id):
            abort(400)
        return "", 204

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
