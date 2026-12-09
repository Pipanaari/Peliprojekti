import json
from flask import Flask, request, Response

app = Flask(__name__)


@app.route('/save', methods=['POST'])
def save():
    saveObject = request.get_json()

    with open("edistys.json", "w") as f:
        json.dump(saveObject, f, indent=4)

    response = {
        "message": "Game saved successfully",
        "status": 200
    }

    return response


@app.route('/load')
def load():
    try:
        with open("edistys.json", "r") as f:
            saveObject = json.load(f)

        return saveObject

    except FileNotFoundError:
        response = {
            "message": "Save file not found",
            "status": 404
        }

        json_response = json.dumps(response)
        http_response = Response(
            response=json_response,
            status=404,
            mimetype="application/json"
        )

        return http_response


@app.errorhandler(404)
def page_not_found(error_code):
    response = {
        "message": "Page not found.",
        "status": 404
    }

    json_response = json.dumps(response)
    http_response = Response(
        response=json_response,
        status=404,
        mimetype="application/json"
    )

    return http_response


if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)