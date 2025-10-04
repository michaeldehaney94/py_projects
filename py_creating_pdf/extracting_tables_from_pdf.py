# install tabula-py
import tabula

table = tabula.read_pdf('weather.pdf', pages=1)
# pages indicate which page you want to extract the data

# print(table)
print(type(table[0]))
table[0].to_csv('output.csv')