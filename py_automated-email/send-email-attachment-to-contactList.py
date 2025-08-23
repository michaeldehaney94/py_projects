import pandas
import yagmail

# receiver = 'michael.dehaney94@outlook.com'
sender = 'dehaney21@gmail.com'
subject = '**NEW Automated Email**'
password = ''

yag = yagmail.SMTP(user=sender, password=password)
df = pandas.read_csv('contacts.csv')

for index, row in df.iterrows():
    receiver_email = row['email']
    contents = [f"""Hey {row['name']}, I just sent you an email with attachment!""", 'attachment.txt']
    yag.send(to=row['email'], subject=subject, contents=contents)
    print(f"Email Sent to {row['name']}!")