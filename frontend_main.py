import sys
import asyncio
import json

from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QFrame,QSizePolicy, QDockWidget, QTableWidget, QTableWidgetItem, QStackedWidget, QHeaderView, QAbstractItemView, QScrollArea, QStatusBar, QFileDialog
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon 

import  frontend_left_widget
import frontend_middle_widget
import frontend_right_widget

import LLM_Response
import LLM_ReviseCode
import LLM_Chat
import LLM_CreateTable

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(2000, 1200)
        #self.setWindowIcon(QIcon("weather app icon.png"))
        self.setWindowTitle("LLM Grader")
        self.setWindowIcon(QIcon("logo.png")) #ai generated iamge :)
        #self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        #Title
        title = Title()

        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.setContentsMargins(0, 0, 0, 0)
        self.horizontal_box = QHBoxLayout()
        
        #left widgets
        self.left_widget = frontend_left_widget.LeftWidget()
        self.horizontal_box.addWidget(self.left_widget, 2)

        #middle widgets
        self.middle_widget = frontend_middle_widget.MiddleWidget()
        self.horizontal_box.addWidget(self.middle_widget, 3)
        #right widget
        self.right_widget = frontend_right_widget.RightWidget()
        self.horizontal_box.addWidget(self.right_widget, 2)


        central_layout.addWidget(title, 0)
        central_layout.addLayout(self.horizontal_box, 1)

        
        self.setCentralWidget(central)
        self.statusBar().showMessage("Ready")

        self.imported_code = ""
        self.explain_table_num = 0

        #giving buttons command
        self.left_widget.import_code_button.clicked.connect(self.import_button_cmd)
        self.left_widget.explain_code_button.clicked.connect(self.explain_code_cmd)
        self.left_widget.revise_code_button.clicked.connect(self.revise_code_cmd)
        self.left_widget.send_message_button.clicked.connect(self.chat_with_llm_cmd)
        self.middle_widget.regenerate_response_button.clicked.connect(self.regenerate_response_cmd)

    #actions

    #import button
    def import_button_cmd(self):
        
        self.statusBar().showMessage("Importing...")
        file_path, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt)")
        
        if file_path:
            with open(file_path, "r", encoding="utf-8") as f:
                self.imported_code = f.read()
            
            self.statusBar().showMessage("LLM Thinking")
            QApplication.processEvents() #ai helped me troubleshoot this
            self.edited_code = LLM_Response.run_response(self.imported_code)
            print(self.edited_code)
            self.highlighted_code = LLM_Response.run_response2(self.edited_code)
            self.middle_widget.result_label.setText(f"<pre>{self.highlighted_code}</pre>")
            self.statusBar().showMessage("Ready")

            self.table_values = LLM_CreateTable.create_table(self.edited_code)
            try:
                self.table_values = json.loads(self.table_values)
                self.right_widget.list_to_table(self.table_values)
            except:
                print("null")
                self.statusBar().showMessage("Ready")
            

            self.explain_response = LLM_Response.find_explanation(self.edited_code)
            self.right_widget.LLM_result_explain_label.setText(self.explain_response)

            
            self.accuracy_value = LLM_Response.returnConfidence(self.edited_code)
            self.middle_widget.accuracy_label.setText(f"Accuracy: {self.accuracy_value}%")
        else:
            pass



    #explain code
    def explain_code_cmd(self):
        match self.explain_table_num:
            case 0:
                self.right_widget.switchStack.setCurrentWidget(self.right_widget.explain_box)
                self.left_widget.explain_code_button.setText("2. Give Table Results")
                self.explain_table_num = 1
            case 1:
                self.right_widget.switchStack.setCurrentWidget(self.right_widget.table_box)
                self.left_widget.explain_code_button.setText("2. Explain Code")
                self.explain_table_num = 0
        
        

    #revise code
    def revise_code_cmd(self):
        if self.imported_code != "":
            self.statusBar().showMessage("LLM Thinking")
            QApplication.processEvents()
            self.revised_code = LLM_ReviseCode.revise_code(self.edited_code)
            self.revised_and_highlighted_code = LLM_Response.highlighted_code(self.revised_code)
            self.middle_widget.result_label.setText(f"<pre>{self.revised_and_highlighted_code}</pre>")
            self.statusBar().showMessage("Ready")
        else:
            print("hi") #eventually set a label here on top of the ui

    #chat with llm button send
    def chat_with_llm_cmd(self):
        self.statusBar().showMessage("LLM Thinking")
        QApplication.processEvents()

        self.user_text = self.left_widget.line_edit.text()
        self.left_widget.line_edit.clear()
        self.llm_response = LLM_Chat.programs(self.imported_code, self.user_text)
        self.left_widget.chat_label.setText(self.llm_response)
        self.statusBar().showMessage("Ready")

    #regenerate response button stuff
    def regenerate_response_cmd(self):
        self.statusBar().showMessage("LLM Thinking")
        QApplication.processEvents()
        if self.imported_code != "":
            self.edited_code = LLM_Response.run_response(self.imported_code)
            self.highlighted_code = LLM_Response.run_response2(self.edited_code)
            self.middle_widget.result_label.setText(f"<pre>{self.highlighted_code}</pre>")
            
        else:
            print("hi") #label here in future
        self.statusBar().showMessage("Ready")

    

class Title(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("titlebar")
        self.setAttribute(Qt.WA_StyledBackground, True)

        self.title = QLabel("LLM Grader: Java Code Evaluation", self)
        self.setting_button = QPushButton()
        self.setting_button.setIcon(QIcon("setting.png"))

        self.title.setAlignment(Qt.AlignCenter)
        self.title.setObjectName("title")
        self.setting_button.setObjectName("setting_button")
        self.setting_button.setIconSize(QSize(60, 60))
        self.setting_button.setFixedSize(38, 38)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 20, 0)
        layout.addWidget(self.title)
        #layout.addWidget(self.setting_button) #chose not to add a setting for now


        


if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("frontend_style.qss") as style:
        app.setStyleSheet(style.read()) #ai helped me come up with some background colors to use

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

