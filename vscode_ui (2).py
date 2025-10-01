import sys
import os
from abc import ABC, abstractmethod
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTabWidget, QTextEdit, QLabel, QMenuBar, QToolBar,
    QStatusBar, QTreeWidget, QTreeWidgetItem, QListWidget, QPushButton,
    QFrame, QScrollArea, QTableWidget, QTableWidgetItem, QLineEdit,
    QCheckBox, QComboBox, QSpinBox, QSlider, QProgressBar, QGroupBox,
    QFormLayout, QGridLayout, QCalendarWidget, QPlainTextEdit
)
from PySide6.QtCore import Qt, QTimer, Signal, QObject
from PySide6.QtGui import QAction, QIcon, QFont, QPalette, QColor
import json
import importlib.util


class PanelBase(ABC, QWidget):
    """모든 패널의 기본 클래스"""
    
    def __init__(self, name, description=""):
        super().__init__()
        self.name = name
        self.description = description
        self.setup_ui()
    
    @abstractmethod
    def setup_ui(self):
        """UI 설정 - 각 패널에서 구현해야 함"""
        pass
    
    def get_menu_actions(self):
        """이 패널의 메뉴 액션들을 반환"""
        return []
    
    def get_toolbar_actions(self):
        """이 패널의 툴바 액션들을 반환"""
        return []
    
    def on_activate(self):
        """패널이 활성화될 때 호출"""
        pass
    
    def on_deactivate(self):
        """패널이 비활성화될 때 호출"""
        pass
    
    def save_state(self):
        """패널 상태 저장"""
        return {}
    
    def load_state(self, state):
        """패널 상태 복원"""
        pass


class TextEditorPanel(PanelBase):
    """텍스트 에디터 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 툴바
        toolbar = QHBoxLayout()
        
        self.font_combo = QComboBox()
        self.font_combo.addItems(['Consolas', 'Arial', 'Times New Roman'])
        toolbar.addWidget(QLabel("폰트:"))
        toolbar.addWidget(self.font_combo)
        
        self.size_spin = QSpinBox()
        self.size_spin.setRange(8, 72)
        self.size_spin.setValue(12)
        toolbar.addWidget(QLabel("크기:"))
        toolbar.addWidget(self.size_spin)
        
        toolbar.addStretch()
        
        save_btn = QPushButton("저장")
        save_btn.clicked.connect(self.save_file)
        toolbar.addWidget(save_btn)
        
        layout.addLayout(toolbar)
        
        # 에디터
        self.editor = QPlainTextEdit()
        self.editor.setPlainText("# 새로운 텍스트 파일\n여기에 내용을 입력하세요...")
        layout.addWidget(self.editor)
        
        # 이벤트 연결
        self.font_combo.currentTextChanged.connect(self.update_font)
        self.size_spin.valueChanged.connect(self.update_font)
    
    def update_font(self):
        font = QFont(self.font_combo.currentText(), self.size_spin.value())
        self.editor.setFont(font)
    
    def save_file(self):
        print(f"파일 저장: {self.name}")
    
    def get_menu_actions(self):
        save_action = QAction("저장", self)
        save_action.triggered.connect(self.save_file)
        return [save_action]


class DatabaseViewerPanel(PanelBase):
    """데이터베이스 뷰어 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 연결 설정
        connection_group = QGroupBox("데이터베이스 연결")
        conn_layout = QFormLayout(connection_group)
        
        self.host_edit = QLineEdit("localhost")
        self.port_edit = QLineEdit("5432")
        self.db_edit = QLineEdit("mydb")
        self.user_edit = QLineEdit("user")
        
        conn_layout.addRow("호스트:", self.host_edit)
        conn_layout.addRow("포트:", self.port_edit)
        conn_layout.addRow("데이터베이스:", self.db_edit)
        conn_layout.addRow("사용자:", self.user_edit)
        
        connect_btn = QPushButton("연결")
        connect_btn.clicked.connect(self.connect_db)
        conn_layout.addRow(connect_btn)
        
        layout.addWidget(connection_group)
        
        # 테이블 목록
        self.table_list = QListWidget()
        self.table_list.addItems(["users", "products", "orders", "categories"])
        self.table_list.itemClicked.connect(self.load_table)
        layout.addWidget(QLabel("테이블 목록:"))
        layout.addWidget(self.table_list)
        
        # 데이터 테이블
        self.data_table = QTableWidget()
        layout.addWidget(QLabel("데이터:"))
        layout.addWidget(self.data_table)
    
    def connect_db(self):
        print(f"DB 연결: {self.host_edit.text()}:{self.port_edit.text()}")
    
    def load_table(self, item):
        table_name = item.text()
        # 예제 데이터
        self.data_table.setRowCount(3)
        self.data_table.setColumnCount(3)
        self.data_table.setHorizontalHeaderLabels(["ID", "Name", "Value"])
        
        for i in range(3):
            self.data_table.setItem(i, 0, QTableWidgetItem(f"{i+1}"))
            self.data_table.setItem(i, 1, QTableWidgetItem(f"Item {i+1}"))
            self.data_table.setItem(i, 2, QTableWidgetItem(f"Value {i+1}"))


class CalculatorPanel(PanelBase):
    """계산기 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 디스플레이
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setText("0")
        self.display.setAlignment(Qt.AlignRight)
        self.display.setStyleSheet("font-size: 20px; padding: 10px;")
        layout.addWidget(self.display)
        
        # 버튼 그리드
        button_layout = QGridLayout()
        
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text:
                    btn = QPushButton(btn_text)
                    btn.clicked.connect(lambda checked, text=btn_text: self.button_clicked(text))
                    
                    if btn_text == '0':
                        button_layout.addWidget(btn, i, j, 1, 2)  # 0 버튼은 2칸
                    else:
                        button_layout.addWidget(btn, i, j)
        
        layout.addLayout(button_layout)
        
        self.current_value = "0"
        self.operator = None
        self.waiting_for_operand = False
    
    def button_clicked(self, text):
        if text.isdigit() or text == '.':
            if self.waiting_for_operand:
                self.current_value = text
                self.waiting_for_operand = False
            else:
                self.current_value = self.current_value + text if self.current_value != "0" else text
        elif text == 'C':
            self.current_value = "0"
            self.operator = None
        elif text in ['÷', '×', '-', '+']:
            self.operator = text
            self.waiting_for_operand = True
        elif text == '=':
            # 간단한 계산 로직 (실제로는 더 복잡한 구현 필요)
            pass
        
        self.display.setText(self.current_value)


class FileManagerPanel(PanelBase):
    """파일 매니저 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 경로 바
        path_layout = QHBoxLayout()
        self.path_edit = QLineEdit(os.getcwd())
        path_layout.addWidget(QLabel("경로:"))
        path_layout.addWidget(self.path_edit)
        
        refresh_btn = QPushButton("새로고침")
        refresh_btn.clicked.connect(self.refresh_files)
        path_layout.addWidget(refresh_btn)
        
        layout.addLayout(path_layout)
        
        # 파일 트리
        self.file_tree = QTreeWidget()
        self.file_tree.setHeaderLabel("파일 및 폴더")
        layout.addWidget(self.file_tree)
        
        # 파일 정보
        self.info_label = QLabel("파일을 선택하세요")
        layout.addWidget(self.info_label)
        
        self.refresh_files()
    
    def refresh_files(self):
        self.file_tree.clear()
        current_path = self.path_edit.text()
        
        try:
            for item in os.listdir(current_path):
                item_path = os.path.join(current_path, item)
                tree_item = QTreeWidgetItem(self.file_tree, [item])
                
                if os.path.isdir(item_path):
                    tree_item.setText(0, f"📁 {item}")
                else:
                    size = os.path.getsize(item_path)
                    tree_item.setText(0, f"📄 {item} ({size} bytes)")
        except PermissionError:
            error_item = QTreeWidgetItem(self.file_tree, ["접근 권한이 없습니다"])


class TodoListPanel(PanelBase):
    """할 일 목록 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 새 할 일 추가
        add_layout = QHBoxLayout()
        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("새 할 일을 입력하세요")
        add_btn = QPushButton("추가")
        add_btn.clicked.connect(self.add_todo)
        
        add_layout.addWidget(self.todo_input)
        add_layout.addWidget(add_btn)
        layout.addLayout(add_layout)
        
        # 할 일 목록
        self.todo_list = QListWidget()
        layout.addWidget(self.todo_list)
        
        # 버튼들
        button_layout = QHBoxLayout()
        complete_btn = QPushButton("완료")
        complete_btn.clicked.connect(self.complete_todo)
        delete_btn = QPushButton("삭제")
        delete_btn.clicked.connect(self.delete_todo)
        
        button_layout.addWidget(complete_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        
        # Enter 키로 추가
        self.todo_input.returnPressed.connect(self.add_todo)
    
    def add_todo(self):
        text = self.todo_input.text().strip()
        if text:
            self.todo_list.addItem(f"⭕ {text}")
            self.todo_input.clear()
    
    def complete_todo(self):
        current_item = self.todo_list.currentItem()
        if current_item:
            text = current_item.text()
            if text.startswith("⭕"):
                current_item.setText(text.replace("⭕", "✅"))
    
    def delete_todo(self):
        current_row = self.todo_list.currentRow()
        if current_row >= 0:
            self.todo_list.takeItem(current_row)


class PanelManager:
    """패널 관리자"""
    
    def __init__(self):
        self.panels = {}
        self.panel_configs = {}
    
    def register_panel(self, panel_class, category="general"):
        """패널 클래스 등록"""
        panel_name = panel_class.__name__
        self.panels[panel_name] = {
            'class': panel_class,
            'category': category,
            'instance': None
        }
    
    def create_panel(self, panel_name, *args, **kwargs):
        """패널 인스턴스 생성"""
        if panel_name in self.panels:
            panel_info = self.panels[panel_name]
            instance = panel_info['class'](*args, **kwargs)
            panel_info['instance'] = instance
            return instance
        return None
    
    def get_panel_list(self):
        """등록된 패널 목록 반환"""
        return list(self.panels.keys())
    
    def get_panels_by_category(self, category):
        """카테고리별 패널 목록"""
        return [name for name, info in self.panels.items() 
                if info['category'] == category]


class ExtendedVSCodeMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("확장 가능한 개발 환경 - PySide6")
        self.setGeometry(100, 100, 1600, 1000)
        
        # 패널 매니저 초기화
        self.panel_manager = PanelManager()
        self.setup_default_panels()
        
        # UI 설정
        self.setup_dark_theme()
        self.setup_menu_bar()
        self.setup_tool_bar()
        self.setup_central_widget()
        self.setup_status_bar()
        
        # 동적 메뉴 추가
        self.setup_dynamic_menus()
    
    def setup_default_panels(self):
        """기본 패널들 등록"""
        self.panel_manager.register_panel(TextEditorPanel, "editor")
        self.panel_manager.register_panel(DatabaseViewerPanel, "data")
        self.panel_manager.register_panel(CalculatorPanel, "tools")
        self.panel_manager.register_panel(FileManagerPanel, "files")
        self.panel_manager.register_panel(TodoListPanel, "productivity")
    
    def setup_dark_theme(self):
        """다크 테마 설정"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
                color: #cccccc;
            }
            QMenuBar {
                background-color: #2d2d30;
                color: #cccccc;
                border: none;
                padding: 4px;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 4px 8px;
            }
            QMenuBar::item:selected {
                background-color: #3c3c3c;
            }
            QToolBar {
                background-color: #2d2d30;
                border: none;
                spacing: 2px;
                padding: 4px;
            }
            QTabWidget::pane {
                border: 1px solid #3c3c3c;
                background-color: #252526;
            }
            QTabBar::tab {
                background-color: #2d2d30;
                color: #cccccc;
                padding: 8px 12px;
                margin-right: 2px;
                border: 1px solid #3c3c3c;
            }
            QTabBar::tab:selected {
                background-color: #1e1e1e;
                border-bottom: 2px solid #007acc;
            }
            QTabBar::tab:hover {
                background-color: #3c3c3c;
            }
            QSplitter::handle {
                background-color: #3c3c3c;
                width: 2px;
                height: 2px;
            }
            QTreeWidget, QListWidget, QTextEdit, QTableWidget, QPlainTextEdit, QLineEdit {
                background-color: #1e1e1e;
                color: #cccccc;
                border: 1px solid #3c3c3c;
                selection-background-color: #264f78;
            }
            QGroupBox {
                color: #cccccc;
                border: 1px solid #3c3c3c;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QStatusBar {
                background-color: #007acc;
                color: white;
                border: none;
            }
            QPushButton {
                background-color: #0e639c;
                color: white;
                border: none;
                padding: 6px 12px;
                border-radius: 3px;
                min-width: 60px;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
            QPushButton:pressed {
                background-color: #0d5a8f;
            }
            QComboBox, QSpinBox {
                background-color: #3c3c3c;
                color: #cccccc;
                border: 1px solid #555;
                padding: 4px;
                border-radius: 2px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                border: none;
            }
        """)
    
    def setup_menu_bar(self):
        """메뉴바 설정"""
        menubar = self.menuBar()
        
        # 파일 메뉴
        file_menu = menubar.addMenu('파일')
        file_menu.addAction(QAction('새 파일', self))
        file_menu.addAction(QAction('열기', self))
        file_menu.addSeparator()
        file_menu.addAction(QAction('저장', self))
        
        # 편집 메뉴
        edit_menu = menubar.addMenu('편집')
        edit_menu.addAction(QAction('실행 취소', self))
        edit_menu.addAction(QAction('다시 실행', self))
        
        # 보기 메뉴
        view_menu = menubar.addMenu('보기')
        view_menu.addAction(QAction('파일 탐색기', self))
        view_menu.addAction(QAction('터미널', self))
        
        # 패널 메뉴 (동적 생성)
        self.panels_menu = menubar.addMenu('패널')
    
    def setup_dynamic_menus(self):
        """동적 패널 메뉴 설정"""
        categories = {
            'editor': '에디터',
            'data': '데이터',
            'tools': '도구',
            'files': '파일',
            'productivity': '생산성'
        }
        
        for category_key, category_name in categories.items():
            category_menu = self.panels_menu.addMenu(category_name)
            panels = self.panel_manager.get_panels_by_category(category_key)
            
            for panel_name in panels:
                action = QAction(panel_name, self)
                action.triggered.connect(lambda checked, name=panel_name: self.add_panel_to_tab(name))
                category_menu.addAction(action)
    
    def setup_tool_bar(self):
        """툴바 설정"""
        toolbar = QToolBar()
        self.addToolBar(toolbar)
        
        # 기본 버튼들
        new_btn = QPushButton("새 파일")
        toolbar.addWidget(new_btn)
        
        open_btn = QPushButton("열기")
        toolbar.addWidget(open_btn)
        
        save_btn = QPushButton("저장")
        toolbar.addWidget(save_btn)
        
        toolbar.addSeparator()
        
        # 패널 추가 버튼
        add_panel_btn = QPushButton("패널 추가")
        add_panel_btn.clicked.connect(self.show_panel_selector)
        toolbar.addWidget(add_panel_btn)
    
    def setup_central_widget(self):
        """중앙 위젯 설정"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 메인 스플리터
        self.main_splitter = QSplitter(Qt.Horizontal)
        
        # 좌측 패널
        self.left_tabs = QTabWidget()
        self.left_tabs.setMaximumWidth(350)
        self.left_tabs.setTabsClosable(True)
        self.left_tabs.tabCloseRequested.connect(lambda index: self.close_tab(self.left_tabs, index))
        self.main_splitter.addWidget(self.left_tabs)
        
        # 중앙 패널
        self.center_tabs = QTabWidget()
        self.center_tabs.setTabsClosable(True)
        self.center_tabs.tabCloseRequested.connect(lambda index: self.close_tab(self.center_tabs, index))
        self.main_splitter.addWidget(self.center_tabs)
        
        # 우측 패널
        self.right_tabs = QTabWidget()
        self.right_tabs.setMaximumWidth(350)
        self.right_tabs.setTabsClosable(True)
        self.right_tabs.tabCloseRequested.connect(lambda index: self.close_tab(self.right_tabs, index))
        self.main_splitter.addWidget(self.right_tabs)
        
        # 스플리터 비율 설정
        self.main_splitter.setSizes([300, 800, 300])
        
        # 수직 스플리터
        vertical_splitter = QSplitter(Qt.Vertical)
        vertical_splitter.addWidget(self.main_splitter)
        
        # 하단 패널
        self.bottom_tabs = QTabWidget()
        self.bottom_tabs.setMaximumHeight(250)
        self.bottom_tabs.setTabsClosable(True)
        self.bottom_tabs.tabCloseRequested.connect(lambda index: self.close_tab(self.bottom_tabs, index))
        vertical_splitter.addWidget(self.bottom_tabs)
        
        vertical_splitter.setSizes([700, 200])
        main_layout.addWidget(vertical_splitter)
        
        # 기본 패널들 추가
        self.add_default_panels()
    
    def add_default_panels(self):
        """기본 패널들 추가"""
        # 텍스트 에디터를 중앙에
        text_editor = self.panel_manager.create_panel('TextEditorPanel', 'main.py')
        self.center_tabs.addTab(text_editor, 'main.py')
        
        # 파일 매니저를 좌측에
        file_manager = self.panel_manager.create_panel('FileManagerPanel', '파일 탐색기')
        self.left_tabs.addTab(file_manager, '파일 탐색기')
        
        # 할 일 목록을 우측에
        todo_list = self.panel_manager.create_panel('TodoListPanel', '할 일 목록')
        self.right_tabs.addTab(todo_list, '할 일 목록')
    
    def add_panel_to_tab(self, panel_name, target_location="center"):
        """패널을 지정된 탭 위젯에 추가"""
        panel = self.panel_manager.create_panel(panel_name, panel_name)
        if panel:
            # 위치에 따라 적절한 탭 위젯 선택
            if target_location == "left":
                tab_widget = self.left_tabs
            elif target_location == "right":
                tab_widget = self.right_tabs
            elif target_location == "bottom":
                tab_widget = self.bottom_tabs
            else:
                tab_widget = self.center_tabs
            
            tab_widget.addTab(panel, panel_name)
            tab_widget.setCurrentWidget(panel)
            
            # 패널 활성화
            panel.on_activate()
    
    def show_panel_selector(self):
        """패널 선택 다이얼로그 표시 (간단한 버전)"""
        # 실제 구현에서는 QDialog를 사용하여 더 나은 UI 제공
        panels = self.panel_manager.get_panel_list()
        print("사용 가능한 패널들:", panels)
        
        # 예제: 계산기 패널 추가
        self.add_panel_to_tab('CalculatorPanel', "right")
    
    def close_tab(self, tab_widget, index):
        """탭 닫기"""
        if tab_widget.count() > 1:
            widget = tab_widget.widget(index)
            if hasattr(widget, 'on_deactivate'):
                widget.on_deactivate()
            tab_widget.removeTab(index)
    
    def setup_status_bar(self):
        """상태바 설정"""
        status_bar = QStatusBar()
        self.setStatusBar(status_bar)
        status_bar.showMessage("확장 가능한 개발 환경이 준비되었습니다")


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = ExtendedVSCodeMainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
