from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QFrame,QSizePolicy, QDockWidget, QTableWidget, QTableWidgetItem, QStackedWidget, QHeaderView, QAbstractItemView, QScrollArea
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon 


class MiddleWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.result_label = QLabel()
        self.accuracy_label = QLabel("Accuracy: NA%")
        self.regenerate_response_button = QPushButton("Regenerate Response")

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.result_label)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.scroll_area.setFrameShape(QFrame.NoFrame)
        self.scroll_area.setObjectName("scroll_area")
        
        self.result_label.setObjectName("result_label")
        self.result_label.setAlignment(Qt.AlignTop)
        self.result_label.setWordWrap(True)

        self.accuracy_label.setObjectName("accuracy_label")

        self.regenerate_response_button.setObjectName("regenerate_response")
        self.regenerate_response_button.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)


        self.hresult = QHBoxLayout()
        self.hresult.addWidget(self.accuracy_label)
        self.hresult.addWidget(self.regenerate_response_button)

        self.vresult = QVBoxLayout()
        self.vresult.addWidget(self.scroll_area)
        self.vresult.addLayout(self.hresult)

        self.result_label.setObjectName("result_label")
        self.setLayout(self.vresult)
