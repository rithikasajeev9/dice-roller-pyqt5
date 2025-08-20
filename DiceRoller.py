import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QSpinBox, QPushButton, QTextEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class DiceRollerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.dice_art = {
            1: ("┌─────────┐",
                "│         │",
                "│    ●    │",
                "│         │",
                "└─────────┘"),
            2: ("┌─────────┐",
                "│  ●      │",
                "│         │",
                "│      ●  │",
                "└─────────┘"),
            3: ("┌─────────┐",
                "│  ●      │",
                "│    ●    │",
                "│      ●  │",
                "└─────────┘"),
            4: ("┌─────────┐",
                "│  ●   ●  │",
                "│         │",
                "│  ●   ●  │",
                "└─────────┘"),
            5: ("┌─────────┐",
                "│  ●   ●  │",
                "│    ●    │",
                "│  ●   ●  │",
                "└─────────┘"),
            6: ("┌─────────┐",
                "│  ●   ●  │",
                "│  ●   ●  │",
                "│  ●   ●  │",
                "└─────────┘")
        }
        self.initUI()
        
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        title = QLabel("Dice Roller")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold; margin: 10px;")
        layout.addWidget(title)
        
        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel("Number of dice:"))
        
        self.dice_spinbox = QSpinBox()
        self.dice_spinbox.setRange(1, 10)
        self.dice_spinbox.setValue(1)
        input_layout.addWidget(self.dice_spinbox)
        
        self.roll_button = QPushButton("Roll Dice")
        self.roll_button.clicked.connect(self.roll_dice)
        input_layout.addWidget(self.roll_button)
        
        layout.addLayout(input_layout)
        
        self.dice_display = QTextEdit()
        self.dice_display.setReadOnly(True)
        self.dice_display.setFont(QFont("Courier", 10))
        self.dice_display.setMaximumHeight(200)
        layout.addWidget(self.dice_display)

        self.total_label = QLabel("Total: 0")
        self.total_label.setAlignment(Qt.AlignCenter)
        self.total_label.setStyleSheet("font-size: 16px; font-weight: bold; margin: 10px;")
        layout.addWidget(self.total_label)
        
        self.setWindowTitle("Dice Roller")
        self.setGeometry(300, 300, 500, 400)
        
    def roll_dice(self):
        num_of_dice = self.dice_spinbox.value()
        dice = [random.randint(1, 6) for _ in range(num_of_dice)]
        total = sum(dice)
        
        display_text = ""
        for line in range(5):
            for die in dice:
                display_text += self.dice_art.get(die)[line] + " "
            display_text += "\n"
        
        self.dice_display.setText(display_text)
        self.total_label.setText(f"Total: {total}")

def main():
    app = QApplication(sys.argv)
    window = DiceRollerApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()