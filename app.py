from flask import Flask, render_template, request
import csv
import os
import requests
import threading
from urllib.parse import quote

app = Flask(__name__)

# Background Email Alert Function (so the page never hangs)
def send_email_alert(name, phone, email, course):
    url = "https://api.web3forms.com/submit"
    payload = {
        "access_key": "007aa89d-b3d1-4cd0-a578-fa04ca3d4327",
        "subject": f"New Admission Enquiry: {name}",
        "from_name": "Student Admission Hub",
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Course": course,
    }
    try:
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
        }
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        print("Web3Forms response:", response.status_code, response.text)
    except Exception as e:
        print("Email error:", e)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "")
    phone = request.form.get("phone", "")
    email = request.form.get("email", "")
    course = request.form.get("course", "")

    file_exists = os.path.isfile("enquiries.csv")

    with open("enquiries.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Phone", "Email", "Course"])

        writer.writerow([name, phone, email, course])

    # Run email sending in the background so Thank You page loads instantly
    threading.Thread(
        target=send_email_alert, args=(name, phone, email, course)
    ).start()

    # Create WhatsApp Click-to-Chat link
    wa_text = f"Hello, I am {name}. I submitted an admission enquiry for {course}. Phone: {phone}, Email: {email}"
    wa_link = f"https://wa.me/918259905352?text={quote(wa_text)}"

    return render_template("thank_you.html", name=name, wa_link=wa_link)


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
@app.route("/thank-you")
def thank_you():
    return render_template("thank_you.html")

if __name__ == "__main__":
    app.run(debug=True)
