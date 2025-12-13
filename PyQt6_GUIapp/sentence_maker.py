from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit


def make_sentence():
    input_text = text.text()
    output_label.setText(input_text.capitalize() + '.')



app = QApplication([])
# this is the window you will add all the widget layouts
window = QWidget()
window.setWindowTitle('Sentence Maker')

#adding widgets
layout = QVBoxLayout()
# layout = QHBoxLayout()

# input box
text = QLineEdit()
layout.addWidget(text)

# button
btn = QPushButton('Make')
layout.addWidget(btn)
btn.clicked.connect(make_sentence)

# output text in label
output_label = QLabel('')
layout.addWidget(output_label)

# run gui app
window.setLayout(layout)
window.show()
app.exec()
