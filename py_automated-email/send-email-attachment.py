import yagmail

receiver = 'michael.dehaney94@outlook.com'
sender = 'dehaney21@gmail.com'
subject = 'Python automated email'
# convert the content into a list and add the file in the 2nd index
contents = ["""This is an Automated generated email for email testing""", 'attachment.txt']
password = ''


yag = yagmail.SMTP(user=sender, password=password)
yag.send(to=receiver, subject=subject, contents=contents)
print("Email Sent!")