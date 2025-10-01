import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTabWidget, QTextEdit, QLabel, QMenuBar, QToolBar,
    QStatusBar, QTreeWidget, QTreeWidgetItem, QListWidget, QPushButton,
    QFrame, QScrollArea, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QAction, QIcon, QFont, QPalette, QColor


class VSCodeMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("VSCode Style UI - PySide6")
        self.setGeometry(100, 100, 1400, 900)
        
        # 다크 테마 설정
        self.setup_dark_theme()
        
        # UI 구성 요소들 초기화
        self.setup_menu_bar()
        self.setup_tool_bar() 
        self.setup_central_widget()
        self.setup_status_bar()
        
        # 예제 콘텐츠 추가
        self.add_sample_content()

    def setup_dark_theme(self):
        """VSCode 스타일의 다크 테마 설정"""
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
            QTreeWidget, QListWidget, QTextEdit, QTableWidget {
                background-color: #1e1e1e;
                color: #cccccc;
                border: 1px solid #3c3c3c;
                selection-background-color: #264f78;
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
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
            QScrollBar:vertical {
                background-color: #2d2d30;
                width: 12px;
                border: none;
            }
            QScrollBar::handle:vertical {
                background-color: #424242;
                min-height: 20px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #4f4f4f;
            }
        """)

    def setup_menu_bar(self):
        """상단 메뉴바 설정"""
        menubar = self.menuBar()
        
        # File 메뉴
        file_menu = menubar.addMenu('파일')
        new_action = QAction('새 파일', self)
        new_action.setShortcut('Ctrl+N')
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)
        
        open_action = QAction('열기', self)
        open_action.setShortcut('Ctrl+O')
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        save_action = QAction('저장', self)
        save_action.setShortcut('Ctrl+S')
        file_menu.addAction(save_action)
        
        # Edit 메뉴
        edit_menu = menubar.addMenu('편집')
        edit_menu.addAction(QAction('실행 취소', self))
        edit_menu.addAction(QAction('다시 실행', self))
        edit_menu.addSeparator()
        edit_menu.addAction(QAction('복사', self))
        edit_menu.addAction(QAction('붙여넣기', self))
        
        # View 메뉴
        view_menu = menubar.addMenu('보기')
        view_menu.addAction(QAction('명령 팔레트', self))
        view_menu.addAction(QAction('파일 탐색기', self))
        view_menu.addAction(QAction('터미널', self))

    def setup_tool_bar(self):
        """상단 툴바 설정"""
        toolbar = QToolBar()
        self.addToolBar(toolbar)
        
        # 툴바 버튼들
        new_btn = QPushButton("새 파일")
        new_btn.clicked.connect(self.new_file)
        toolbar.addWidget(new_btn)
        
        open_btn = QPushButton("열기")
        toolbar.addWidget(open_btn)
        
        save_btn = QPushButton("저장")
        toolbar.addWidget(save_btn)
        
        toolbar.addSeparator()
        
        run_btn = QPushButton("실행")
        toolbar.addWidget(run_btn)
        
        debug_btn = QPushButton("디버그")
        toolbar.addWidget(debug_btn)

    def setup_central_widget(self):
        """중앙 위젯 설정 - 메인 레이아웃"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 메인 레이아웃
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 상단 패널 (추가 툴바 영역)
        self.top_panel = self.create_top_panel()
        main_layout.addWidget(self.top_panel)
        
        # 중단 스플리터 (좌측, 중앙, 우측 패널)
        self.middle_splitter = QSplitter(Qt.Horizontal)
        
        # 좌측 패널
        self.left_panel = self.create_left_panel()
        self.middle_splitter.addWidget(self.left_panel)
        
        # 중앙 패널
        self.center_panel = self.create_center_panel()
        self.middle_splitter.addWidget(self.center_panel)
        
        # 우측 패널
        self.right_panel = self.create_right_panel()
        self.middle_splitter.addWidget(self.right_panel)
        
        # 스플리터 비율 설정
        self.middle_splitter.setSizes([250, 800, 250])
        
        # 수직 스플리터 (중단 + 하단)
        vertical_splitter = QSplitter(Qt.Vertical)
        vertical_splitter.addWidget(self.middle_splitter)
        
        # 하단 패널
        self.bottom_panel = self.create_bottom_panel()
        vertical_splitter.addWidget(self.bottom_panel)
        
        # 수직 스플리터 비율 설정
        vertical_splitter.setSizes([600, 200])
        
        main_layout.addWidget(vertical_splitter)

    def create_top_panel(self):
        """상단 패널 생성"""
        top_widget = QFrame()
        top_widget.setMaximumHeight(40)
        top_widget.setStyleSheet("background-color: #2d2d30; border-bottom: 1px solid #3c3c3c;")
        
        layout = QHBoxLayout(top_widget)
        layout.setContentsMargins(10, 5, 10, 5)
        
        # 브레드크럼 또는 추가 네비게이션
        breadcrumb = QLabel("프로젝트 > src > main.py")
        breadcrumb.setStyleSheet("color: #cccccc;")
        layout.addWidget(breadcrumb)
        
        layout.addStretch()
        
        # 검색 버튼
        search_btn = QPushButton("검색")
        search_btn.setMaximumHeight(25)
        layout.addWidget(search_btn)
        
        return top_widget

    def create_left_panel(self):
        """좌측 패널 생성 (파일 탐색기, 검색 등)"""
        left_tabs = QTabWidget()
        left_tabs.setMaximumWidth(300)
        
        # 파일 탐색기 탭
        file_explorer = QTreeWidget()
        file_explorer.setHeaderLabel("파일 탐색기")
        
        # 예제 파일 구조
        root = QTreeWidgetItem(file_explorer, ["프로젝트"])
        src_folder = QTreeWidgetItem(root, ["src"])
        QTreeWidgetItem(src_folder, ["main.py"])
        QTreeWidgetItem(src_folder, ["utils.py"])
        QTreeWidgetItem(src_folder, ["config.py"])
        
        docs_folder = QTreeWidgetItem(root, ["docs"])
        QTreeWidgetItem(docs_folder, ["README.md"])
        QTreeWidgetItem(docs_folder, ["guide.md"])
        
        file_explorer.expandAll()
        left_tabs.addTab(file_explorer, "탐색기")
        
        # 검색 탭
        search_widget = QWidget()
        search_layout = QVBoxLayout(search_widget)
        search_layout.addWidget(QLabel("파일에서 검색"))
        search_layout.addWidget(QTextEdit())
        left_tabs.addTab(search_widget, "검색")
        
        # Git 탭
        git_widget = QWidget()
        git_layout = QVBoxLayout(git_widget)
        git_layout.addWidget(QLabel("소스 제어"))
        git_list = QListWidget()
        git_list.addItems(["변경된 파일: main.py", "새 파일: test.py"])
        git_layout.addWidget(git_list)
        left_tabs.addTab(git_widget, "Git")
        
        return left_tabs

    def create_center_panel(self):
        """중앙 패널 생성 (메인 에디터 영역)"""
        center_tabs = QTabWidget()
        center_tabs.setTabsClosable(True)
        center_tabs.tabCloseRequested.connect(self.close_tab)
        
        # 기본 에디터 탭들
        editor1 = QTextEdit()
        editor1.setPlainText("# main.py\nprint('Hello, World!')\n\ndef main():\n    pass")
        center_tabs.addTab(editor1, "main.py")
        
        editor2 = QTextEdit()
        editor2.setPlainText("# utils.py\n\ndef helper_function():\n    return 'Helper'")
        center_tabs.addTab(editor2, "utils.py")
        
        self.center_tabs = center_tabs  # 나중에 탭 추가를 위해 참조 저장
        return center_tabs

    def create_right_panel(self):
        """우측 패널 생성 (아웃라인, 익스텐션 등)"""
        right_tabs = QTabWidget()
        right_tabs.setMaximumWidth(300)
        
        # 아웃라인 탭
        outline = QTreeWidget()
        outline.setHeaderLabel("아웃라인")
        
        # 예제 아웃라인
        functions = QTreeWidgetItem(outline, ["함수"])
        QTreeWidgetItem(functions, ["main()"])
        QTreeWidgetItem(functions, ["helper_function()"])
        
        variables = QTreeWidgetItem(outline, ["변수"])
        QTreeWidgetItem(variables, ["config"])
        QTreeWidgetItem(variables, ["data"])
        
        outline.expandAll()
        right_tabs.addTab(outline, "아웃라인")
        
        # 익스텐션 탭
        extensions_widget = QWidget()
        ext_layout = QVBoxLayout(extensions_widget)
        ext_layout.addWidget(QLabel("확장"))
        
        ext_list = QListWidget()
        ext_list.addItems([
            "Python Extension",
            "Git Lens",
            "Prettier",
            "ESLint",
            "Bracket Pair Colorizer"
        ])
        ext_layout.addWidget(ext_list)
        right_tabs.addTab(extensions_widget, "확장")
        
        # 디버거 탭
        debugger_widget = QWidget()
        debug_layout = QVBoxLayout(debugger_widget)
        debug_layout.addWidget(QLabel("디버거"))
        
        debug_table = QTableWidget(3, 2)
        debug_table.setHorizontalHeaderLabels(["변수", "값"])
        debug_table.setItem(0, 0, QTableWidgetItem("x"))
        debug_table.setItem(0, 1, QTableWidgetItem("10"))
        debug_table.setItem(1, 0, QTableWidgetItem("y"))
        debug_table.setItem(1, 1, QTableWidgetItem("20"))
        debug_table.setItem(2, 0, QTableWidgetItem("result"))
        debug_table.setItem(2, 1, QTableWidgetItem("30"))
        
        debug_layout.addWidget(debug_table)
        right_tabs.addTab(debugger_widget, "디버거")
        
        return right_tabs

    def create_bottom_panel(self):
        """하단 패널 생성 (터미널, 출력 등)"""
        bottom_tabs = QTabWidget()
        bottom_tabs.setMaximumHeight(250)
        
        # 터미널 탭
        terminal = QTextEdit()
        terminal.setPlainText("$ python main.py\nHello, World!\n$ ")
        terminal.setFont(QFont("Consolas", 10))
        bottom_tabs.addTab(terminal, "터미널")
        
        # 출력 탭
        output = QTextEdit()
        output.setPlainText("빌드 성공\n실행 시간: 0.123초\n메모리 사용량: 45MB")
        bottom_tabs.addTab(output, "출력")
        
        # 문제 탭
        problems = QListWidget()
        problems.addItems([
            "경고: 사용되지 않은 변수 'temp' (라인 15)",
            "오류: 정의되지 않은 함수 'undefined_func' (라인 23)"
        ])
        bottom_tabs.addTab(problems, "문제")
        
        # 디버그 콘솔 탭
        debug_console = QTextEdit()
        debug_console.setPlainText("> print(locals())\n{'__name__': '__main__', 'x': 10, 'y': 20}\n> ")
        bottom_tabs.addTab(debug_console, "디버그 콘솔")
        
        return bottom_tabs

    def setup_status_bar(self):
        """하단 상태바 설정"""
        status_bar = QStatusBar()
        self.setStatusBar(status_bar)
        
        # 좌측 정보
        status_bar.showMessage("줄 1, 열 1")
        
        # 우측 정보
        encoding_label = QLabel("UTF-8")
        status_bar.addPermanentWidget(encoding_label)
        
        language_label = QLabel("Python")
        status_bar.addPermanentWidget(language_label)
        
        # 실시간 시간 업데이트
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_status)
        self.timer.start(1000)

    def add_sample_content(self):
        """예제 콘텐츠 추가"""
        # 추가 에디터 탭 생성 기능
        pass

    def new_file(self):
        """새 파일 생성"""
        new_editor = QTextEdit()
        new_editor.setPlainText("# 새 파일\n")
        tab_count = self.center_tabs.count()
        self.center_tabs.addTab(new_editor, f"untitled-{tab_count + 1}")
        self.center_tabs.setCurrentIndex(tab_count)

    def close_tab(self, index):
        """탭 닫기"""
        if self.center_tabs.count() > 1:  # 최소 1개 탭은 유지
            self.center_tabs.removeTab(index)

    def update_status(self):
        """상태바 업데이트"""
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        self.statusBar().showMessage(f"줄 1, 열 1 | {current_time}")


class TabManager:
    """탭 관리를 위한 헬퍼 클래스"""
    def __init__(self, tab_widget):
        self.tab_widget = tab_widget
        
    def add_text_tab(self, title, content=""):
        """텍스트 에디터 탭 추가"""
        editor = QTextEdit()
        editor.setPlainText(content)
        self.tab_widget.addTab(editor, title)
        return editor
    
    def add_custom_tab(self, title, widget):
        """커스텀 위젯 탭 추가"""
        self.tab_widget.addTab(widget, title)
        return widget


def main():
    app = QApplication(sys.argv)
    
    # 어플리케이션 스타일 설정
    app.setStyle('Fusion')
    
    window = VSCodeMainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
