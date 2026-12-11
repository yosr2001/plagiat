
from flask import Flask, render_template, request
from plagiarism import extract_text, check_plagiarism

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {".txt", ".pdf", ".docx"}


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    error = None

    if request.method == "POST":

        file1 = request.files.get("file1")
        file2 = request.files.get("file2")

        try:
            if not file1 or not file2:
                raise ValueError("Please upload both documents.")

            ext1 = "." + file1.filename.rsplit(".", 1)[-1].lower()
            ext2 = "." + file2.filename.rsplit(".", 1)[-1].lower()

            if ext1 not in ALLOWED_EXTENSIONS or ext2 not in ALLOWED_EXTENSIONS:
                raise ValueError("Only PDF, DOCX and TXT files are supported.")

            text1 = extract_text(file1, ext1)
            text2 = extract_text(file2, ext2)

            similarity = check_plagiarism(text1, text2)

            result = {
                "similarity": similarity,
                "status": (
                    "High similarity"
                    if similarity >= 70
                    else "Low similarity"
                )
            }

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
