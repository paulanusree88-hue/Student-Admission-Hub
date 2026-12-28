from flask import Flask, render_template, request
import csv
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    course = request.form.get("course")

    file_exists = os.path.isfile("enquiries.csv")

    with open("enquiries.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Phone", "Email", "Course"])

        writer.writerow([name, phone, email, course])

    return "Your enquiry has been submitted successfully!"
@app.route("/college/ramaiah")
def ramaiah():
    return render_template("college_details.html")
@app.route("/college/pes")
def pes():
    return render_template("pes_details.html")
@app.route("/college/bmsce")
def bmsce():
    return render_template("bmsce_details.html")
@app.route("/college/dsce")
def dsce():
    return render_template("dsce_details.html")
@app.route("/college/rvce")
def rvce():
    return render_template("rvce_details.html")
@app.route("/college/bmsit")
def bmsit():
    return render_template("bmsit_details.html")
if __name__ == "__main__":
    app.run(debug=True)