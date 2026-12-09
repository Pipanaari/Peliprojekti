# islandMap = {
#                 "west lake": {
#                     "rooms" : ["cliffs", "vines", "south roads"],
#                     "usable" : {
#                         "plastic bottle" : ["You filled the plastic bottle full of water.\n", 0, 0, 0],
#                         "binoculars" : ["Looking east you could see the other side of the lake from here.\nNothing that interesting though.\n", "You looked into the water...\nThese don't make the water any clearer to see through...\n", 4, 4, 0]
#                     }
#                 },
#                 "cliffs" : {
#                     "item" : ["glass shard", 0], #[item name, id]
#                     "rooms" : ["west lake", "north roads"],
#                     "hint" : "It looks like you could almost get on top of these cliffs, but it's just beyond your reach.\n",
#                     "usable" : {
#                         "box" : ["You origamied the cardboard into a sturdy stool. With the stool down, you can now jump up from here!\n", "With the cardboard stool down you're able to jump on top from here!\n", 3, 3, 0] #[All use messages, tag, id, 0 = reusable 1 = one time use]
#                     },
#                     "unlockable" : "top cliffs"
#                 },
#                 "top cliffs" : {
#                     "item" : ["plastic bottle", 2],
#                     "rooms" : ["cliffs"],
#                     "usable" : {
#                         "binoculars" : ["", 0, 0, 0]
#                     }
#                 },
#                 "vines" : {
#                     "rooms" : ["west lake", "north roads"],
#                     "usable" : {
#                         "glass shard" : ["You sliced a way open with the sharp piece of glass! You can now go through.\n", 0, 1, 1]
#                     },
#                     "unlockable" : "behind vines"
#                 },
#                 "behind vines" : {
#                     "item" : ["box", 1],
#                     "rooms" : ["vines"]
#                 },
#                 "north roads" : {
#                     "item" : ["metal scrap", 0],
#                     "rooms" : ["cliffs", "vines"]
#                 },
#                 "south roads" : {
#                     "rooms" : ["west lake", "boulder", "east lake"]
#                 },
#                 "boulder" : {
#                     "item" : ["binoculars", 0],
#                     "rooms" : ["south roads"],
#                     "usable" : {
#                         "binoculars" : ["Standing on top of the boulder, you could see some more trash on top of the cliffs.\n", "You can see the top of the cliffs look as clean as ever!\n", 2, 0, 0]
#                     }
#                 },
#                 "east lake" : {
#                     "rooms" : ["south roads"],
#                     "hint" : "There's something at the distant, but you can't quite make it out.\n",
#                     "usable" : {
#                         "binoculars" : ["There's a cardboard box behind some vines in the distance! Maybe you can figure out a way to get past the vines.\n", "There's a cardboard box behind the recently cut vines. Did you really return here to admire your work from afar?\n","There's not a cardboard box behind some vines in the distance. It also looks like some of the vines got shorter.\n", 1, 0, 0],
#                         "plastic bottle" : ["You filled the plastic bottle full of water.\n", 0, 0, 0]
#                     }
#                 }
#             }

# currentRoom = "East Lake"
# inventory = []
# player = "Adventurer"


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
        "message": "Invalid endpoint",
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