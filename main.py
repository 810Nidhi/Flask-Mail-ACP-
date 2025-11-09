from flask import Flask
from flask_mail import Mail, Message
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)


app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT'))
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS') == 'True'
app.config['MAIL_USE_SSL'] = os.getenv('MAIL_USE_SSL') == 'True'

mail = Mail(app)
print("Loaded email:", os.getenv('MAIL_USERNAME'))
@app.route('/sendmail')
def send_mail():
    msg = Message(
        subject='Hello from Flask',
        sender='nidhigopalka2@gmail.com',
        recipients=['gopalkaanil@gmail.com']
    )
    msg.body = "This mail is from Flask!"
    mail.send(msg)
    return "<h3>Mail sent successfully!</h3>"
if __name__ == '__main__':
    print("Server is starting... Visit: http://127.0.0.1:5000/sendmail")
    app.run(debug=True)







