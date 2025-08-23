import smtplib

sender = 'michael.dehaney94@outlook.com'
receiver = 'dehaney21@gmail.com'
password = ''

message = """\
Subject: **Sam Sharpe last words**

Sam Sharpe's famous last words before being hanged were, "I would rather die upon yonder gallows than live in slavery".

"""

server = smtplib.SMTP('smtp-mail.outlook.com', 587)
server.starttls()
server.login(user=sender, password=password)
server.sendmail(sender, receiver, message)
server.quit()
