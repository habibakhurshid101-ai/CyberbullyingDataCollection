
from flask import Flask, render_template, request
import csv
import os

app = Flask(__name__)

CSV_FILE = "CyberbullyingData.csv"

categories = [
    "age",
    "ethnicity",
    "gender",
    "religion",
    "other_cyberbullying",
    "not_cyberbullying"
]

# Create CSV file if it does not exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["tweet_text", "cyberbullying_type"])


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        comment = request.form.get("comment", "").strip()
        category = request.form.get("category", "").strip()
        consent = request.form.get("consent")

        if not comment:
            message = "Please enter a social media comment."

        elif category not in categories:
            message = "Please select a valid category."

        elif consent != "yes":
            message = "Please provide consent before submitting."

        else:
            with open(
                CSV_FILE,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)
                writer.writerow([comment, category])

            message = "Your response has been submitted successfully!"

    return render_template(
        "index.html",
        categories=categories,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)

if __name__ == "__main__":
    app.run(debug=False)

