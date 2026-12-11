import sys
from PySide.QtGui import *

class MainWindow(QWidget):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setWindowTitle("Title")
        self.setGeometry(300, 300, 600, 300)  # Wider window for multiple columns
        self.initUI()

    def initUI(self):
        gridLayout = QGridLayout()

        fields = [
            ("Author", QLineEdit()),
            ("Title", QLineEdit()),
            ("Bodytext 1", QTextEdit()),
            ("Bodytext 2", QTextEdit()),
            ("Bodytext 3", QTextEdit()),
            ("Extra 1", QLineEdit()),
            ("Extra 2", QLineEdit()),
            ("Extra 3", QTextEdit()),
        ]

        col_count = 4
        for index, (label_text, widget) in enumerate(fields):
            row = index // col_count
            col = (index % col_count) * 2
            gridLayout.addWidget(QLabel(label_text), row, col)
            gridLayout.addWidget(widget, row, col + 1)

        self.setLayout(gridLayout)

if __name__ == '__main__':
    try:
        myApp = QApplication(sys.argv)
        mainWindow = MainWindow()
        mainWindow.show()
        myApp.exec_()
        sys.exit(0)
    except NameError:
        print("Name Error:", sys.exc_info()[1])
    except SystemExit:
        print("Closing Window...")
    except Exception:
        print(sys.exc_info()[1])
