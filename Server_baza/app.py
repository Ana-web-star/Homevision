from datetime import datetime

from flask import Flask, render_template, jsonify
from api_senzori import api_bp, data_store
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

username = 'Ana_Balan_server'
password = 'i8iGzOxf7efV374H'

sender = 'ana.balan@mesota.ro'
recipient = 'ana_balan@outlook.com'

def send_alert(msg_text):
    msg = MIMEMultipart()
    msg['Subject'] = "ALERTA HOMEVISION"
    msg['From'] = sender
    msg['To'] = recipient

    msg.attach(MIMEText(msg_text, 'plain'))

    server = smtplib.SMTP('mail.smtp2go.com', 2525)
    server.ehlo()
    server.login(username, password)
    server.sendmail(sender, recipient, msg.as_string())
    server.close()

last_motion = False
last_gas = False

app = Flask(__name__)

app.register_blueprint(api_bp)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/data")
def api_data():
    global last_motion, last_gas
    now = datetime.now()
    if data_store["motion"] == 1 and not last_motion:
        send_alert("MISCĂRI DETECTATE ÎN CASĂ! Ora: " + now.strftime("%Y-%m-%d %H:%M:%S"))
        last_motion = True
    if data_store["motion"] == 0:
        last_motion = False
    if data_store["gas"] > 200 and not last_gas:
        send_alert("NIVEL PERICULOS DE GAZ METAN! Valoare: " + str(data_store["gas"]) + " Ora: " + now.strftime("%Y-%m-%d %H:%M:%S"))
        last_gas = True
    if data_store["gas"] <= 200:
        last_gas = False
    return jsonify(data_store)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)