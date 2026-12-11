import sys
from PySide.QtGui import *

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Title")
        self.setGeometry(300, 300, 600, 300)
        self.setup_layout()

    def setup_layout(self):
        gridLayout = QGridLayout()

        # Row 0
        gridLayout.addWidget(QLabel("Author"), 0, 0)
        gridLayout.addWidget(QLineEdit(), 0, 1)
        gridLayout.addWidget(QLabel("Title"), 0, 2)
        gridLayout.addWidget(QLineEdit(), 0, 3)

        # Row 1
        gridLayout.addWidget(QLabel("Bodytext 1"), 1, 0)
        gridLayout.addWidget(QTextEdit(), 1, 1)
        gridLayout.addWidget(QLabel("Bodytext 2"), 1, 2)
        gridLayout.addWidget(QTextEdit(), 1, 3)

        # Row 2
        gridLayout.addWidget(QLabel("Bodytext 3"), 2, 0)
        gridLayout.addWidget(QTextEdit(), 2, 1)

        self.setLayout(gridLayout)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    mainWindow = MainWindow()
    mainWindow.show()
    sys.exit(app.exec_())
