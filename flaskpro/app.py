from flask import Flask, render_template, request, session, redirect, url_for
import random
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
app.secret_key = "secret_key"

# Replace with your email and app password
SENDER_EMAIL = "vidyanjaligundubogula6@gmail.com"
APP_PASSWORD = "buxl iyvw wriu jzdv"


def send_otp(email, otp):
    msg = MIMEText(f"Your OTP is: {otp}")
    msg["Subject"] = "Email Verification OTP"
    msg["From"] = SENDER_EMAIL
    msg["To"] = email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]

        otp = str(random.randint(100000, 999999))
        session["otp"] = otp
        session["email"] = email

        send_otp(email, otp)

        return redirect(url_for("verify"))

    return render_template("login.html")

@app.route("/verify", methods=["GET", "POST"])
def verify():
    if request.method == "POST":
        user_otp = request.form["otp"]

        if user_otp == session.get("otp"):
            return redirect(url_for("success"))
        else:
            return "Invalid OTP"

    return render_template("verify.html")

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)