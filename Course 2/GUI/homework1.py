from PySide6.QtWidgets import QApplication, QMainWindow, QComboBox
from PySide6.QtGui import QAction
from PySide6.QtCore import Slot
import sys

class GUI(QMainWindow):
    def __init__(self):
        super().__init__()

        file_menu = self.menuBar().addMenu("File")
        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(self.quit_app)
        file_menu.addAction(quit_action)

        combo = QComboBox()
        combo.addItems(["First", "Second", "Third"])
        combo.currentTextChanged.connect(self.print_selection)

        self.setCentralWidget(combo)

        self.show()

    @Slot()
    def quit_app(self):
        sys.exit()

    @Slot(str)
    def print_selection(self, text):
        print(text)

q_app = QApplication(sys.argv)
gui = GUI()
q_app.exec()


