from fpdf import FPDF

# P - portrait orientation
# L - landscape orientation
pdf = FPDF(orientation='P', unit='pt', format='A4')

# add a page
pdf.add_page()

pdf.image('bayside.png', w=80, h=80)

# to add a row or line in a document, you add cells
# define the font of the cell
pdf.set_font(family='Times', style='B', size=24)
# add title in the center of the page
pdf.cell(w=0, h=50, text='Bayside Cafe Jamaica', align='C', ln=1)
# ln - break line

pdf.set_font(family='Times', style='B', size=14)
pdf.cell(w=0, h=15, text='Description', ln=1)

pdf.set_font(family='Times', size=12)
txt1 = """Bayside Cafe Jamaica is a coffee shop, established in 2025, located in the capital of Morant Bay, Saint Thomas, Jamaica. Bayside Cafe serves brewed 100% Jamaican coffee grown by local Jamaican farmers in the hills of Saint Andrews and Blue Mountain area. Along with imported coffee from the latin country of Panama."""
pdf.multi_cell(w=0, h=15, text=txt1, ln=1)
# when you want to wrap text on a page, use the 'pdf.multi_cell()' method

pdf.set_font(family='Times', style='B', size=14)
pdf.cell(w=145, h=25, text='Blue Mountain Coffee:')

pdf.set_font(family='Times', size=14)
pdf.cell(w=100, h=25, text='Arabica', ln=1)

pdf.set_font(family='Times', style='B', size=14)
pdf.cell(w=100, h=25, text='Geisha Coffee:')

pdf.set_font(family='Times', size=14)
pdf.cell(w=100, h=25, text='Jasmine and Citrus', ln=1)


pdf.output('output.pdf')