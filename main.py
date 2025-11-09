from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'nidhigopalka2@gmail.com'
app.config['MAIL_PASSWORD'] = 'aoalpblapsmlfujp'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)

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







