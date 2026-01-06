from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # IMPORTANT: avoid GUI/thread issues
import matplotlib.pyplot as plt
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
PLOT_FOLDER = os.path.join(BASE_DIR, "static", "plots")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)

# =========================
# UPLOAD CSV
# =========================
@app.route("/upload", methods=["POST"])
def upload_file():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file part"}), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({"error": "No selected file"}), 400

        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        df = pd.read_csv(filepath)

        return jsonify({
            "filename": filename,
            "columns": list(df.columns),
            "preview": df.head(100).to_dict(orient="records")  # 🔥 THIS MAKES TABLE WORK
        })

    except Exception as e:
        print("UPLOAD ERROR:", e)
        return jsonify({"error": str(e)}), 500


# =========================
# GENERATE PLOT
# =========================
@app.route("/plot", methods=["POST"])
def generate_plot():
    try:
        data = request.json
        filename = data.get("filename")
        plot_type = data.get("plot_type")

        if not filename or not plot_type:
            return jsonify({"error": "Missing filename or plot type"}), 400

        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(filepath):
            return jsonify({"error": "File not found"}), 404

        df = pd.read_csv(filepath)

        plt.clf()

        if plot_type == "histogram":
            col = data.get("column")
            if col not in df.columns:
                return jsonify({"error": "Invalid column"}), 400

            df[col].hist(bins=20)
            plt.title(f"Histogram of {col}")
            plt.xlabel(col)
            plt.ylabel("Frequency")

        elif plot_type == "boxplot":
            col = data.get("column")
            if col not in df.columns:
                return jsonify({"error": "Invalid column"}), 400

            df.boxplot(column=col)
            plt.title(f"Boxplot of {col}")

        elif plot_type == "scatter":
            x = data.get("x")
            y = data.get("y")
            if x not in df.columns or y not in df.columns:
                return jsonify({"error": "Invalid columns"}), 400

            plt.scatter(df[x], df[y])
            plt.title(f"{x} vs {y}")
            plt.xlabel(x)
            plt.ylabel(y)

        else:
            return jsonify({"error": "Invalid plot type"}), 400

        plot_filename = f"{uuid.uuid4()}.png"
        plot_path = os.path.join(PLOT_FOLDER, plot_filename)
        plt.tight_layout()
        plt.savefig(plot_path)
        plt.close()

        return jsonify({
            "image_url": f"/static/plots/{plot_filename}"
        })

    except Exception as e:
        print("PLOT ERROR:", e)
        return jsonify({"error": str(e)}), 500


# =========================
# SERVE PLOTS
# =========================
@app.route("/static/plots/<path:filename>")
def serve_plot(filename):
    return send_from_directory(PLOT_FOLDER, filename)


# =========================
# HOME
# =========================
@app.route("/")
def home():
    return "CSV Visualizer Backend Running 🚀"


if __name__ == "__main__":
    app.run(debug=True)
