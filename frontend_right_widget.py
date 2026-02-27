from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QFrame,QSizePolicy, QDockWidget, QTableWidget, QTableWidgetItem, QStackedWidget, QHeaderView, QAbstractItemView, QScrollArea
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon 


class RightWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.main_box = QVBoxLayout()
        self.setLayout(self.main_box)

        self.switchStack = QStackedWidget()
        self.main_box.addWidget(self.switchStack, 1)

        self.create_table()
        self.create_explanation()
        self.create_highlight_legend()

        self.switchStack.addWidget(self.table_box)
        self.switchStack.addWidget(self.explain_box)
        self.switchStack.setCurrentWidget(self.table_box)
        


        self.input_title = QLabel("Result")
        self.input_title.setObjectName("second_title")
        self.input_title.setAlignment(Qt.AlignCenter)

        self.main_box.addWidget(self.input_title)
        self.main_box.addWidget(self.switchStack)
        self.main_box.addWidget(self.highlight_box)

    def create_table(self):
        self.table_box = QFrame()
        self.table_box.setObjectName("leftwidgetframes")

        self.vtable = QVBoxLayout()
        self.table_box.setLayout(self.vtable)

        self.table_label = QLabel("Code Summary")
        self.table_label.setObjectName("code_summary_title")

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Line", "Type", "Mistake"])

        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(False)
        self.table.setTextElideMode(Qt.ElideNone)
        self.table.setWordWrap(True)
        
        #next three lines ai helped me
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.NoSelection)
        self.table.setFocusPolicy(Qt.NoFocus)


        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)   
        
        self.table.setObjectName("mistake_table")

        self.vtable.addWidget(self.table_label)
        self.vtable.addWidget(self.table)


        #testing
    def list_to_table(self, data):
        self.table.setRowCount(0)
        spacing = "     "
        
        for i in data:
            r = self.table.rowCount()
            self.table.insertRow(r)

            line = i["Line"]
            typ  = i["Error Type"]
            msg  = i["Description"]

            self.table.setItem(r, 0, QTableWidgetItem(spacing + str(line)))
            self.table.setItem(r, 1, QTableWidgetItem(spacing + typ))
            self.table.setItem(r, 2, QTableWidgetItem(msg))

        self.table.resizeRowsToContents()


    def create_explanation(self):
        self.explain_box = QFrame()
        self.explain_box.setObjectName("leftwidgetframes")

        self.vexplain = QVBoxLayout()
        self.explain_box.setLayout(self.vexplain)
        self.vexplain.setContentsMargins(0, 0, 0, 0)


        self.scroll_area3 = QScrollArea()
        
        self.scroll_area3.setWidgetResizable(True)
        self.scroll_area3.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area3.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.scroll_area3.setFrameShape(QFrame.NoFrame)
        self.scroll_area3.setObjectName("scroll_area")
        self.vexplain.addWidget(self.scroll_area3)

        self.explain_title = QLabel("Code Explanation")
        self.LLM_result_explain_label = QLabel()
        

        self.explain_title.setObjectName("explain_title")
        self.LLM_result_explain_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.LLM_result_explain_label.setObjectName("LLM_result_explain_label")
        self.LLM_result_explain_label.setAlignment(Qt.AlignTop)
        self.LLM_result_explain_label.setWordWrap(True)

        self.scroll_area3.setWidget(self.LLM_result_explain_label)

        self.vexplain.addWidget(self.explain_title)
        self.vexplain.addWidget(self.scroll_area3, 1)
        #self.vexplain.addWidget(self.return_to_table_button)

    def create_highlight_legend(self):
        self.highlight_box = QFrame()
        self.highlight_box.setObjectName("highlightframes")

        self.vhighlight = QVBoxLayout()
        self.highlight_box.setLayout(self.vhighlight)

        self.legend_label = QLabel("Legend")
        self.syntax_label = QLabel('Syntax Errors: <span style="color:yellow;">Yellow</span>')
        self.logic_label = QLabel('Logic Errors: <span style="color:lightblue;">Blue</span>')
        self.style_label = QLabel('Style Errors: <span style="color:lightgreen;">Green</span>')
        self.other_label = QLabel('Other Errors: <span style="color:pink;">Pink</span>')

        self.legend_label.setObjectName("legend_labels")
        self.syntax_label.setObjectName("legend_labels")
        self.logic_label.setObjectName("legend_labels") 
        self.style_label.setObjectName("legend_labels")
        self.other_label.setObjectName("legend_labels")          

        self.vhighlight.addWidget(self.legend_label)
        self.vhighlight.addWidget(self.syntax_label)
        self.vhighlight.addWidget(self.logic_label)
        self.vhighlight.addWidget(self.style_label)
        self.vhighlight.addWidget(self.other_label)