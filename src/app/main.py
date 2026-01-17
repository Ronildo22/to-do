from flask import Flask, jsonify, request


COLUMNS = ["Não Iniciado", "Fazendo", "Concluido"]


def create_app() -> Flask:
    """
    Factory that builds a simple in-memory task board with fixed columns.
    """
    app = Flask(__name__)
    board = {column: [] for column in COLUMNS}

    def find_task(column: str, task_name: str):
        for task in board[column]:
            if task["taskName"] == task_name:
                return task
        return None

    def task_exists(task_name: str) -> bool:
        return any(task_name == task["taskName"] for tasks in board.values() for task in tasks)

    def error_response(message: str, status_code: int = 400):
        return jsonify({"status": "error", "message": message}), status_code

    @app.post("/createTask")
    def create_task():
        payload = request.get_json(silent=True) or {}
        task_name = payload.get("taskName")
        describe_task = payload.get("describeTask")

        if not task_name:
            return error_response("taskName is required")
        if not describe_task:
            return error_response("describeTask is required")
        if task_exists(task_name):
            return error_response("Task already exists", status_code=409)

        board["Não Iniciado"].append({"taskName": task_name, "describeTask": describe_task})
        return jsonify({"status": "success", "message": "The task created in Não Iniciado column"}), 201

    @app.get("/listColumn")
    def list_column():
        column_name = request.args.get("columnName")

        if not column_name:
            return error_response("columnName is required")
        if column_name not in board:
            return error_response("Invalid column name", status_code=404)

        return jsonify({"columnName": column_name, "tasks": board[column_name]}), 200

    @app.put("/moveColumn")
    def move_column():
        payload = request.get_json(silent=True) or {}
        current_column = payload.get("Currentcolumn") or payload.get("currentColumn")
        target_column = payload.get("targetColumn")
        task_name = payload.get("taskName")

        if not current_column:
            return error_response("Currentcolumn is required")
        if not target_column:
            return error_response("targetColumn is required")
        if not task_name:
            return error_response("taskName is required")
        if current_column not in board or target_column not in board:
            return error_response("Invalid column name", status_code=404)
        if current_column == target_column:
            return error_response("Currentcolumn and targetColumn must differ")

        task = find_task(current_column, task_name)
        if not task:
            return error_response("Task not found in the current column", status_code=404)
        board[current_column].remove(task)
        board[target_column].append(task)

        return jsonify(
            {"status": "success", "message": f"Task moved from {current_column} to {target_column}"}
        ), 200

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
