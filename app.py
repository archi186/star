from flask import Flask, request, jsonify
from models import Spaceship, Mission, CrewMember

app = Flask(__name__)

spaceships = []
missions = []

@app.route('/api/v1/spaceships', methods=['GET'])
def get_spaceships():
    return jsonify([ship.to_dict() for ship in spaceships])

@app.route('/api/v1/spaceships', methods=['POST'])
def create_spaceship():
    data = request.get_json()
    if not data or 'name' not in data or 'type_' not in data:
        return jsonify({"error": "Отсутствуют обязательные поля"}), 400

    try:
        spaceship_id = len(spaceships) + 1
        new_ship = Spaceship(spaceship_id, data['name'], data['type_'])
        spaceships.append(new_ship)
        return jsonify(new_ship.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/v1/spaceships/<int:spaceship_id>', methods=['PUT'])
def update_spaceship_status(spaceship_id):
    ship = next((s for s in spaceships if s.spaceship_id == spaceship_id), None)
    if not ship:
        return jsonify({"error": "Космический корабль не найден"}), 404

    data = request.get_json()
    if 'status' not in data:
        return jsonify({"error": "Требуется поле 'status'"}), 400

    try:
        ship.update_status(data['status'])
        return jsonify(ship.to_dict())
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/v1/spaceships/<int:spaceship_id>', methods=['DELETE'])
def delete_spaceship(spaceship_id):
    global spaceships
    ship = next((s for s in spaceships if s.spaceship_id == spaceship_id), None)
    if not ship:
        return jsonify({"error": "Космический корабль не найден"}), 404

    spaceships = [s for s in spaceships if s.spaceship_id != spaceship_id]
    return jsonify({"message": "Космический корабль удален"}), 200

@app.route('/api/v1/missions', methods=['GET'])
def get_missions():
    return jsonify([mission.to_dict() for mission in missions])

@app.route('/api/v1/missions', methods=['POST'])
def create_mission():
    data = request.get_json()
    if not data or 'name' not in data or 'goal' not in data:
        return jsonify({"error": "Отсутствуют обязательные поля"}), 400

    try:
        mission_id = len(missions) + 1
        new_mission = Mission(mission_id, data['name'], data['goal'])
        missions.append(new_mission)
        return jsonify(new_mission.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/v1/missions/<int:mission_id>/add_ship', methods=['POST'])
def add_ship_to_mission(mission_id):
    mission = next((m for m in missions if m.mission_id == mission_id), None)
    if not mission:
        return jsonify({"error": "Миссия не найдена"}), 404

    data = request.get_json()
    if 'spaceship_id' not in data:
        return jsonify({"error": "Требуется поле 'spaceship_id'"}), 400

    ship = next((s for s in spaceships if s.spaceship_id == data['spaceship_id']), None)
    if not ship:
        return jsonify({"error": "Корабль не найден"}), 404

    mission.add_spaceship(ship)
    return jsonify(mission.to_dict()), 200


@app.route('/api/v1/missions/<int:mission_id>', methods=['PUT'])
def update_mission_status(mission_id):
    mission = next((m for m in missions if m.mission_id == mission_id), None)
    if not mission:
        return jsonify({"error": "Миссия не найдена"}), 404

    data = request.get_json()
    if 'status' not in data:
        return jsonify({"error": "Требуется поле 'status'"}), 400

    try:
        mission.status = data['status']
        return jsonify(mission.to_dict())
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.errorhandler(404)
def not_found_error(error):
    return jsonify({"error": "Ресурс не найден"}), 404


@app.errorhandler(400)
def bad_request_error(error):
    return jsonify({"error": "Неверный запрос"}), 400


@app.route('/api/v1', methods=['GET'])
def home():
    return "Сервер работает!", 200


if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000)