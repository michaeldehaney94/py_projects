import yagmail
import os
import time

receiver = 'michael.dehaney94@outlook.com'
sender = 'dehaney21@gmail.com'
subject = 'Python automated email'
content = """This is an Automated generated email for email testing"""
password = ''

while True:
    yag = yagmail.SMTP(user=sender, password=password)
    yag.send(to=receiver, subject=subject, contents=content)
    print("Email sent!")
    time.sleep(60)