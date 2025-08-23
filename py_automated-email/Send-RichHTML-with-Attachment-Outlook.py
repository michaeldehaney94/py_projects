import smtplib
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email import encoders

sender = 'michael.dehaney94@outlook.com'
receiver = 'dehaney21@gmail.com'
password = ''

message = MIMEMultipart()
message['From'] = sender
message['To'] = receiver
message['Subject'] = 'Hello again!'

body = """
<h2>Hi there!</h2>
There are only two cats flying today!
Let's hope for more!
"""

mimetext = MIMEText (body, 'html')
message.attach(mimetext)
attachment_path = 'girl.jpg'
attachment_file = open(attachment_path, 'rb')
payload = MIMEBase ('application', 'octate-stream')
payload.set_payload(attachment_file.read())
encoders.encode_base64(payload)
payload.add_header('Content-Disposition', 'attachment', filename=attachment_path)
message.attach(payload)

server = smtplib.SMTP('smtp-mail.outlook.com', 587)
server.starttls()
server.login(user=sender, password=password)
message_text = message.as_string()
print(message_text)
server.sendmail (sender, receiver, message_text)
server.quit()