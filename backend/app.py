# backend/app.py
import os
import json
import base64
from flask import Flask, request, jsonify
from flask_cors import CORS
from tryon import overlay_cloth_on_human
from recommender import get_outfit_recommendation  # Import recommender logic

app = Flask(__name__)
CORS(app)

# ---------------- Config ----------------
UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "static/results"
WARDROBE_FILE = os.path.join(os.path.dirname(__file__), "wardrobe.json")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# Initialize wardrobe file if not exists
if not os.path.exists(WARDROBE_FILE):
    with open(WARDROBE_FILE, "w") as f:
        json.dump([], f)


# ---------------- Home ----------------
@app.route('/')
def home():
    return jsonify({"status": "ok", "message": "Backend running!"})


# ---------------- Try-On Route ----------------
@app.route('/tryon', methods=['POST'])
def tryon():
    try:
        data = request.get_json()
        body_b64 = data.get('body')
        cloth_b64 = data.get('cloth')

        if not body_b64 or not cloth_b64:
            return jsonify({'status': 'error', 'message': 'Missing image data'}), 400

        result_b64 = overlay_cloth_on_human(body_b64, cloth_b64)
        if not result_b64:
            return jsonify({'status': 'error', 'message': 'Try-on failed'}), 500

        # Save output image
        file_name = f"outfit_{len(os.listdir(RESULT_FOLDER)) + 1}.png"
        result_path = os.path.join(RESULT_FOLDER, file_name)
        with open(result_path, "wb") as f:
            f.write(base64.b64decode(result_b64))

        return jsonify({'status': 'ok', 'result': result_b64, 'filename': file_name})
    except Exception as e:
        print("Error in /tryon:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------- Wardrobe: GET ----------------
@app.route('/wardrobe', methods=['GET'])
def get_wardrobe():
    try:
        with open(WARDROBE_FILE, 'r') as f:
            data = json.load(f)
        return jsonify({'status': 'ok', 'wardrobe': data})
    except Exception as e:
        print("Error loading wardrobe:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------- Wardrobe: POST ----------------
@app.route('/wardrobe', methods=['POST'])
def add_to_wardrobe():
    try:
        data = request.get_json()
        filename = data.get('filename')

        if not filename:
            return jsonify({'status': 'error', 'message': 'Filename missing'}), 400

        wardrobe = []
        if os.path.exists(WARDROBE_FILE):
            with open(WARDROBE_FILE, 'r') as f:
                try:
                    wardrobe = json.load(f)
                except json.JSONDecodeError:
                    wardrobe = []

        # Avoid duplicates
        if filename not in wardrobe:
            wardrobe.append(filename)

        with open(WARDROBE_FILE, 'w') as f:
            json.dump(wardrobe, f, indent=4)

        return jsonify({'status': 'ok', 'message': 'Added to wardrobe'})
    except Exception as e:
        print("Error adding to wardrobe:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------- Wardrobe: DELETE ----------------
@app.route('/wardrobe/<filename>', methods=['DELETE'])
def delete_from_wardrobe(filename):
    try:
        if not os.path.exists(WARDROBE_FILE):
            return jsonify({'status': 'error', 'message': 'Wardrobe file not found'}), 404

        with open(WARDROBE_FILE, 'r') as f:
            wardrobe = json.load(f)

        if filename in wardrobe:
            wardrobe.remove(filename)

        with open(WARDROBE_FILE, 'w') as f:
            json.dump(wardrobe, f, indent=4)

        # Also delete image if exists
        img_path = os.path.join(RESULT_FOLDER, filename)
        if os.path.exists(img_path):
            os.remove(img_path)

        return jsonify({'status': 'ok', 'message': 'Deleted successfully'})
    except Exception as e:
        print("Error deleting from wardrobe:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------- AI Outfit Recommender ----------------
@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        data = request.get_json()
        query = data.get('query', '').strip()

        if not query:
            return jsonify({'status': 'error', 'message': 'No query provided'}), 400

        recommendation = get_outfit_recommendation(query)

        return jsonify({'status': 'ok', 'response': recommendation})
    except Exception as e:
        print("Error in /recommend:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------- Run Server ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
