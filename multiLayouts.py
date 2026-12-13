import sys 
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel
)

app = QApplication(sys.argv) 

window = QWidget()
window.setWindowTitle("Layout Test 2")

layoutV = QVBoxLayout()

label1 = QLabel("Layout test (vertical)")
button1 = QPushButton("Button 1")
button2 = QPushButton("Don't push me")

layoutV.addWidget(label1)
layoutV.addWidget(button1)
layoutV.addWidget(button2)

layoutH = QHBoxLayout()

hButton = QPushButton("Big button hehe")

layoutH.addWidget(hButton)
layoutH.addLayout(layoutV)

mainLayout = QVBoxLayout()

mainLabel = QLabel("Top label above all")
mainLayout.addWidget(mainLabel)

mainLayout.addLayout(layoutH)

window.setLayout(mainLayout)

window.show()

sys.exit(app.exec())