from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        try:
            crop = request.form.get("crop")
            farm_size = float(request.form.get("farm_size"))
            budget = float(request.form.get("budget"))
            image = request.files.get("image")

            if crop != "Tomato":
                return render_template(
                    "index.html",
                    error="Only Tomato crop is supported."
                )

            if not image or image.filename == "":
                return render_template(
                    "index.html",
                    error="Please upload a tomato leaf image."
                )

            if not allowed_file(image.filename):
                return render_template(
                    "index.html",
                    error="Upload JPG, JPEG or PNG image."
                )

            if farm_size <= 0 or budget <= 0:
                return render_template(
                    "index.html",
                    error="Please enter valid farm size and budget."
                )

            filename = secure_filename(image.filename)
            filename = f"{uuid.uuid4().hex}_{filename}"

            image_path = os.path.join(UPLOAD_FOLDER, filename)
            image.save(image_path)

            from agent import run_agent

            result = run_agent(
                image_path=image_path,
                farm_size=farm_size,
                budget=budget
            )

            return render_template(
                "index.html",
                result=result,
                filename=filename
            )

        except Exception as e:
            return render_template(
                "index.html",
                error=f"Processing error: {str(e)}"
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)