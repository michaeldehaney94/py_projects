import pandas
# install openpyxl to load excel data
from fpdf import FPDF

df = pandas.read_excel('data.xlsx')
# print(df)

# iterate over the data
for index, row in df.iterrows():
    # print(row['name'])
    pdf = FPDF(orientation='P', unit='pt', format='A4')
    pdf.add_page()
    pdf.set_font(family='Times', style='B', size=24)

    pdf.cell(w=0, h=50, text=row['name'], align='C', ln=1)

    # for loop to iterate through columns
    # [1: ] iterate from 1 to the end
    for column in df.columns[1:]:
        # column
        pdf.set_font(family='Times', style='B', size=14)
        pdf.cell(w=100, h=25, text=f'{column.title()}:')
        # row
        pdf.set_font(family='Times', size=14)
        pdf.cell(w=100, h=25, text=row[column], ln=1)

    pdf.output(f"{row['name']}.pdf")

    # # column
    # pdf.set_font(family='Times', style='B', size=14)
    # pdf.cell(w=100, h=25, text='Kingdom:')
    # # row
    # pdf.set_font(family='Times', size=14)
    # pdf.cell(w=100, h=25, text=row['kingdom'], ln=1)
    #
    # # column
    # pdf.set_font(family='Times', style='B', size=14)
    # pdf.cell(w=100, h=25, text='Phylum:')
    # # row
    # pdf.set_font(family='Times', size=14)
    # pdf.cell(w=100, h=25, text=row['phylum'], ln=1)

    # pdf.output(f"{row['name']}.pdf")


