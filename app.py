from flask import Flask, render_template, request
import csv
import os
import smtplib
import threading
from email.message import EmailMessage
from urllib.parse import quote

app = Flask(__name__)

# Background Email Alert Function (so the page never hangs)
def send_email_alert(name, phone, email, course):
    mail_user = os.environ.get("MAIL_USER")
    mail_pass = os.environ.get("MAIL_PASS")
    receiver = os.environ.get("RECEIVER_EMAIL", mail_user)

    if not mail_user or not mail_pass or not receiver:
        print("Email credentials missing in environment variables.")
        return

    msg = EmailMessage()
    msg["Subject"] = f"New Admission Enquiry: {name}"
    msg["From"] = mail_user
    msg["To"] = receiver
    msg.set_content(
        f"New Student Enquiry!\n\n"
        f"Name: {name}\n"
        f"Phone: {phone}\n"
        f"Email: {email}\n"
        f"Course: {course}\n"
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as smtp:
            smtp.login(mail_user, mail_pass)
            smtp.send_message(msg)
        print("Email alert sent successfully!")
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


if __name__ == "__main__":
    app.run(debug=True)
