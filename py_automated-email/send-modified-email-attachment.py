import yagmail

import pandas
import yagmail

# receiver = 'michael.dehaney94@outlook.com'
sender = 'dehaney21@gmail.com'
subject = '**NEW Automated Email**'
password = ''

yag = yagmail.SMTP(user=sender, password=password)
df = pandas.read_csv('contacts1.csv')

# write content to file
def generate_file(filename, content):
    with open(filename, 'w') as file:
        file.write(str(content))

for index, row in df.iterrows():
    name = row['name']
    filename = name+".txt"
    amount = row['amount']
    receiver_email = row['email']

    generate_file(filename, amount)

    contents = [f"""Hey {name} you have to pay {amount} the bills attached to this email""", filename,]

    yag.send(to=receiver_email, subject=subject, contents=contents)
    print(f"Email Sent to {name}!")