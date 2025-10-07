import smtplib, ssl, os


def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")
    receiver = os.getenv("EMAIL_RECEIVER", username) # defaults to sender

    if not username or not password:
        raise ValueError("❌ Missing email credentials. Set EMAIL_USER and EMAIL_PASS environment variables.")

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)