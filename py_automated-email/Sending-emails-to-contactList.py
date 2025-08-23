import pandas
import yagmail

sender = 'dehaney21@gmail.com'
subject = 'Python automated email'
# content = """This is an Automated generated email for email testing"""
password = ''

# login to email
yag = yagmail.SMTP(user=sender, password=password)

# read emails from csv file
df = pandas.read_csv('contacts.csv')
# print(df)

# the index tells you the positioning of each row in the list
for index, row in df.iterrows():
    yag.send(to=row['email'], subject=subject, contents=f"""Hi {row['name']}, I have sent you a copy of an automated email script. """)
    print(f"Email Sent to {row['name']}!")