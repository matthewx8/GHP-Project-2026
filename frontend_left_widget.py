from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QFrame,QSizePolicy, QDockWidget, QTableWidget, QTableWidgetItem, QStackedWidget, QHeaderView, QAbstractItemView, QScrollArea
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon 

class LeftWidget(QWidget): #split into different defs in the future, but im too lazy right now
    def __init__(self):
        super().__init__()
        

        self.main_box = QVBoxLayout()
        

        self.setLayout(self.main_box)
        self.main_box.setContentsMargins(30, 20, 30, 30)


        self.input_box = QFrame()
        

        self.input_box.setObjectName("leftwidgetframes")
        self.vbox1 = QVBoxLayout()
        
        self.input_box.setLayout(self.vbox1)
        
        self.input_title = QLabel("Inputs")
        self.input_title.setAlignment(Qt.AlignCenter)
        
        self.input_title.setObjectName("second_title")

        #actions
        self.action_title = QLabel("Actions")
        self.action_title.setAlignment(Qt.AlignVCenter)
        self.action_title.setObjectName("action_title")
        self.import_code_button = QPushButton("1. Import New Code")
        self.explain_code_button = QPushButton("2. Explain Code")
        self.revise_code_button = QPushButton("3. Revise Code")

        self.import_code_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.explain_code_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.revise_code_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.vbox1.addWidget(self.action_title)
        self.vbox1.addWidget(self.import_code_button)
        self.vbox1.addWidget(self.explain_code_button)
        self.vbox1.addWidget(self.revise_code_button)

        self.import_code_button.setObjectName("left_button1")
        self.explain_code_button.setObjectName("left_button1")
        self.revise_code_button.setObjectName("left_button1")

        
        #llm chatting
        self.main_chat_box = QFrame()
        self.vmainchat = QVBoxLayout()
        self.main_chat_box.setLayout(self.vmainchat)
        self.main_chat_box.setObjectName("leftwidgetframes")
        self.main_chat_box.setContentsMargins(0, 0, 0, 0)
        self.vmainchat.setContentsMargins(0, 0, 0, 0)

        self.scroll_area2 = QScrollArea()
        
        self.scroll_area2.setWidgetResizable(True)
        self.scroll_area2.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area2.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.scroll_area2.setFrameShape(QFrame.NoFrame)
        self.scroll_area2.setObjectName("scroll_area")
        self.vmainchat.addWidget(self.scroll_area2)

        self.chat_box = QFrame()
        self.vheaderbox = QVBoxLayout()
        self.chat_box.setLayout(self.vheaderbox)
        self.chat_box.setContentsMargins(0, 0, 0, 0)
        self.vheaderbox.setContentsMargins(0,0,0,0)

 
        self.sendmessage_box = QFrame()
        self.hmessagebox = QHBoxLayout()
        self.sendmessage_box.setLayout(self.hmessagebox)
        self.sendmessage_box.setObjectName("message_QFrame")
        self.sendmessage_box.setContentsMargins(0, 0, 0, 0)
        self.hmessagebox.setContentsMargins(0,0,0,0)



        self.chat_title_label = QLabel("Chat with LLM")
        self.chat_title_label.setObjectName("chat_title_label")
        self.chat_title_label.setAlignment(Qt.AlignCenter)

        self.chat_label = QLabel("")
        self.chat_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.chat_label.setObjectName("chat_label")
        self.chat_label.setAlignment(Qt.AlignTop)
        self.chat_label.setWordWrap(True)
        self.scroll_area2.setWidget(self.chat_label)

        self.vheaderbox.addWidget(self.chat_title_label)
        self.vheaderbox.addWidget(self.scroll_area2, 1)

        #bottom part           
        self.line_edit = QLineEdit()
        self.send_message_button = QPushButton("Send")

        self.line_edit.setPlaceholderText("Ask anything...")

        self.line_edit.setObjectName("line_edit")
        self.send_message_button.setObjectName("send_button")

        self.hmessagebox.addWidget(self.line_edit, 1)
        self.hmessagebox.addWidget(self.send_message_button)

        self.vmainchat.addWidget(self.chat_box, 1)
        self.vmainchat.addWidget(self.sendmessage_box)
        

        #adding stuff together
        self.main_box.addWidget(self.input_title)
        self.main_box.addWidget(self.input_box)
        self.main_box.addWidget(self.main_chat_box)