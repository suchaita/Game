from flask import Flask, request, jsonify,render_template

from logic.tic_tac_toe import get_ai_move as easy_move
from logic.tic_med import get_ai_move as med_move
from logic.tic_hard import get_ai_move as hard_move
from logic.tic_multi import play_move

app = Flask(__name__)


# ---------------------------
# HOME ROUTE
# ---------------------------
@app.route("/")
def home():
    return render_template("index.html") #“Show the webpage”


# ---------------------------
# AI MOVE ROUTE (EASY / MEDIUM / HARD)
# ---------------------------
@app.route("/ai-move/<level>", methods=["POST"])
def ai_move(level): 
    data = request.json

    # 🔒 validation
    if not data or "board" not in data:
        return jsonify({"error": "board is required"}), 400

    board = data["board"]
    ai_symbol = data.get("ai_symbol", "O")

    # choose AI logic
    if level == "easy":
        move = easy_move(board, ai_symbol)

    elif level == "medium":
        move = med_move(board, ai_symbol)

    elif level == "hard":
        move = hard_move(board, ai_symbol)

    else:
        return jsonify({"error": "Invalid level"}), 400

    return jsonify({"move": move})


# ---------------------------
# MULTIPLAYER MOVE ROUTE
# ---------------------------
@app.route("/play-move", methods=["POST"]) #“/play-move” is the URL endpoint for this route. When a POST request is sent to this URL, the play() function will be executed.
def play():
    data = request.json

    # 🔒 validation
    if not data or "board" not in data or "position" not in data or "symbol" not in data:
        return jsonify({"error": "board, position and symbol are required"}), 400

    board = data["board"]
    position = data["position"]
    symbol = data["symbol"]

    result = play_move(board, position, symbol)

    return jsonify(result)


# ---------------------------
# RUN SERVER
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)