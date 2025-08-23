# Send Single Email
import yagmail

receiver = 'michael.dehaney94@outlook.com'
sender = 'dehaney21@gmail.com'
subject = 'Python automated email'
content = """This is an Automated generated email for email testing"""
password = ''


yag = yagmail.SMTP(user=sender, password=password)
yag.send(to=receiver, subject=subject, contents=content)
print("Email Sent!")