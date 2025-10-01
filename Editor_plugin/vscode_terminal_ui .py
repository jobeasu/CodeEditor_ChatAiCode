import sys
import platform
import os
import subprocess
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTabWidget, QTextEdit, QLabel, QMenuBar, QToolBar,
    QStatusBar, QTreeWidget, QTreeWidgetItem, QListWidget, QPushButton,
    QFrame, QScrollArea, QTableWidget, QTableWidgetItem, QComboBox,
    QMessageBox
)
from PySide6.QtCore import Qt, QTimer, QProcess, QThread, Signal
from PySide6.QtGui import QAction, QIcon, QFont, QPalette, QColor, QTextCursor


class TerminalWidget(QWidget):
    """실제 터미널 기능을 제공하는 위젯"""
    
    def __init__(self):
        super().__init__()
        self.process = None
        self.current_shell = None
        self.setup_ui()
        self.setup_terminal()
    
    def setup_ui(self):
        """터미널 UI 구성"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)
        
        # 상단 컨트롤 패널
        control_panel = QHBoxLayout()
        
        # 쉘 선택 드롭다운
        shell_label = QLabel("터미널:")
        shell_label.setStyleSheet("color: #cccccc;")
        control_panel.addWidget(shell_label)
        
        self.shell_combo = QComboBox()
        self.shell_combo.setStyleSheet("""
            QComboBox {
                background-color: #2d2d30;
                color: #cccccc;
                border: 1px solid #3c3c3c;
                padding: 4px 8px;
                min-width: 150px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: #2d2d30;
                color: #cccccc;
                border: 1px solid #3c3c3c;
                selection-background-color: #264f78;
            }
        """)
        self.shell_combo.currentTextChanged.connect(self.change_shell)
        control_panel.addWidget(self.shell_combo)
        
        control_panel.addStretch()
        
        # 새 터미널 버튼
        new_terminal_btn = QPushButton("새 터미널")
        new_terminal_btn.clicked.connect(self.new_terminal)
        new_terminal_btn.setStyleSheet("""
            QPushButton {
                background-color: #0e639c;
                color: white;
                border: none;
                padding: 4px 8px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
        """)
        control_panel.addWidget(new_terminal_btn)
        
        # 터미널 종료 버튼
        kill_terminal_btn = QPushButton("터미널 종료")
        kill_terminal_btn.clicked.connect(self.kill_terminal)
        kill_terminal_btn.setStyleSheet("""
            QPushButton {
                background-color: #a1260d;
                color: white;
                border: none;
                padding: 4px 8px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #c1360d;
            }
        """)
        control_panel.addWidget(kill_terminal_btn)
        
        layout.addLayout(control_panel)
        
        # 터미널 출력 영역
        self.terminal_output = QTextEdit()
        self.terminal_output.setFont(QFont("Consolas", 10))
        self.terminal_output.setStyleSheet("""
            QTextEdit {
                background-color: #0c0c0c;
                color: #ffffff;
                border: 1px solid #3c3c3c;
                font-family: 'Consolas', 'Monaco', monospace;
            }
        """)
        self.terminal_output.keyPressEvent = self.handle_key_press
        layout.addWidget(self.terminal_output)
        
        # 현재 입력 라인 추적
        self.current_input = ""
        self.command_history = []
        self.history_index = 0
    
    def setup_terminal(self):
        """터미널 초기 설정 및 사용 가능한 쉘 감지"""
        self.available_shells = self.detect_available_shells()
        
        # 쉘 콤보박스에 옵션 추가
        for shell_name, shell_info in self.available_shells.items():
            self.shell_combo.addItem(shell_name)
        
        # 기본 쉘 선택
        if self.available_shells:
            default_shell = list(self.available_shells.keys())[0]
            self.change_shell(default_shell)
    
    def detect_available_shells(self):
        """운영체제에 따라 사용 가능한 쉘 감지"""
        shells = {}
        system = platform.system().lower()
        
        if system == "windows":
            # Windows 쉘들
            if self.check_command_exists("cmd"):
                shells["Command Prompt(기본값)"] = {
                    "command": ["cmd.exe"],
                    "args": []
                }
            
            if self.check_command_exists("powershell"):
                shells["PowerShell"] = {
                    "command": ["powershell.exe"],
                    "args": []
                }
            
            if self.check_command_exists("pwsh"):
                shells["PowerShell Core"] = {
                    "command": ["pwsh.exe"],
                    "args": []
                }
            
            # Git Bash (일반적인 경로들 확인)
            git_bash_paths = [
                "C:\\Program Files\\Git\\bin\\bash.exe",
                "C:\\Program Files (x86)\\Git\\bin\\bash.exe"
            ]
            for path in git_bash_paths:
                if os.path.exists(path):
                    shells["Git Bash"] = {
                        "command": [path],
                        "args": ["--login"]
                    }
                    break
        
        elif system == "linux":
            # Linux 쉘들
            if self.check_command_exists("bash"):
                shells["Bash"] = {
                    "command": ["/bin/bash"],
                    "args": []
                }
            
            if self.check_command_exists("zsh"):
                shells["Zsh"] = {
                    "command": ["/bin/zsh"],
                    "args": []
                }
            
            if self.check_command_exists("fish"):
                shells["Fish"] = {
                    "command": ["/usr/bin/fish"],
                    "args": []
                }
            
            if self.check_command_exists("sh"):
                shells["Sh"] = {
                    "command": ["/bin/sh"],
                    "args": []
                }
        
        elif system == "darwin":  # macOS
            # macOS 쉘들
            if self.check_command_exists("zsh"):
                shells["Zsh (기본값)"] = {
                    "command": ["/bin/zsh"],
                    "args": []
                }
            
            if self.check_command_exists("bash"):
                shells["Bash"] = {
                    "command": ["/bin/bash"],
                    "args": []
                }
            
            if self.check_command_exists("fish"):
                shells["Fish"] = {
                    "command": ["/opt/homebrew/bin/fish"],
                    "args": []
                }
        
        return shells
    
    def check_command_exists(self, command):
        """명령어가 시스템에 존재하는지 확인"""
        try:
            if platform.system().lower() == "windows":
                subprocess.run(["where", command], 
                             check=True, capture_output=True)
            else:
                subprocess.run(["which", command], 
                             check=True, capture_output=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def change_shell(self, shell_name):
        """쉘 변경"""
        if shell_name in self.available_shells:
            self.kill_terminal()  # 기존 터미널 종료
            self.current_shell = shell_name
            self.start_terminal()
    
    def start_terminal(self):
        """터미널 프로세스 시작"""
        if not self.current_shell or self.current_shell not in self.available_shells:
            return
        
        shell_info = self.available_shells[self.current_shell]
        
        self.process = QProcess(self)
        self.process.readyReadStandardOutput.connect(self.handle_stdout)
        self.process.readyReadStandardError.connect(self.handle_stderr)
        self.process.finished.connect(self.handle_finished)
        
        # 환경변수 설정
        env = QProcess.systemEnvironment()
        self.process.setEnvironment(env)
        
        try:
            command = shell_info["command"][0]
            args = shell_info["command"][1:] + shell_info.get("args", [])
            
            self.process.start(command, args)
            
            if self.process.waitForStarted(3000):
                self.append_output(f"터미널 시작됨: {self.current_shell}\n", "#00ff00")
                self.show_prompt()
            else:
                self.append_output(f"터미널 시작 실패: {self.current_shell}\n", "#ff0000")
        
        except Exception as e:
            self.append_output(f"터미널 시작 오류: {str(e)}\n", "#ff0000")
    
    def new_terminal(self):
        """새 터미널 시작"""
        self.start_terminal()
    
    def kill_terminal(self):
        """터미널 프로세스 종료"""
        if self.process and self.process.state() != QProcess.NotRunning:
            self.process.kill()
            self.process.waitForFinished(3000)
            self.append_output("터미널이 종료되었습니다.\n", "#ffff00")
    
    def handle_stdout(self):
        """표준 출력 처리"""
        if self.process:
            data = self.process.readAllStandardOutput()
            text = bytes(data).decode('utf-8', errors='ignore')
            self.append_output(text, "#ffffff")
    
    def handle_stderr(self):
        """표준 에러 처리"""
        if self.process:
            data = self.process.readAllStandardError()
            text = bytes(data).decode('utf-8', errors='ignore')
            self.append_output(text, "#ff9999")
    
    def handle_finished(self, exit_code):
        """프로세스 종료 처리"""
        self.append_output(f"\n프로세스 종료됨 (코드: {exit_code})\n", "#ffff00")
    
    def append_output(self, text, color="#ffffff"):
        """터미널 출력에 텍스트 추가"""
        cursor = self.terminal_output.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        # 색상 적용
        format = cursor.charFormat()
        format.setForeground(QColor(color))
        cursor.setCharFormat(format)
        
        cursor.insertText(text)
        self.terminal_output.setTextCursor(cursor)
        self.terminal_output.ensureCursorVisible()
    
    def show_prompt(self):
        """프롬프트 표시"""
        # 플랫폼별 프롬프트는 쉘이 자동으로 제공
        pass
    
    def handle_key_press(self, event):
        """키 입력 처리"""
        key = event.key()
        text = event.text()
        
        if key == Qt.Key_Return or key == Qt.Key_Enter:
            # Enter 키: 명령 실행
            cursor = self.terminal_output.textCursor()
            cursor.movePosition(QTextCursor.End)
            
            # 현재 라인의 텍스트 가져오기
            cursor.select(QTextCursor.LineUnderCursor)
            line_text = cursor.selectedText()
            
            # 명령어 추출 (프롬프트 제거)
            command = self.extract_command_from_line(line_text)
            
            if command.strip():
                self.command_history.append(command)
                self.history_index = len(self.command_history)
                self.execute_command(command + "\n")
            else:
                self.execute_command("\n")
        
        elif key == Qt.Key_Up:
            # 위 화살표: 명령 히스토리 이전
            if self.command_history and self.history_index > 0:
                self.history_index -= 1
                self.replace_current_line(self.command_history[self.history_index])
        
        elif key == Qt.Key_Down:
            # 아래 화살표: 명령 히스토리 다음
            if self.command_history and self.history_index < len(self.command_history) - 1:
                self.history_index += 1
                self.replace_current_line(self.command_history[self.history_index])
        
        elif key == Qt.Key_Backspace:
            # 백스페이스: 현재 라인에서만 동작
            cursor = self.terminal_output.textCursor()
            if cursor.hasSelection():
                cursor.removeSelectedText()
            else:
                cursor.deletePreviousChar()
        
        elif text and text.isprintable():
            # 일반 문자 입력
            cursor = self.terminal_output.textCursor()
            cursor.insertText(text)
        
        # 기본 동작 수행하지 않음
        event.accept()
    
    def extract_command_from_line(self, line_text):
        """라인에서 명령어 부분만 추출"""
        # 간단한 프롬프트 패턴 제거 ($ > 등)
        import re
        # 일반적인 프롬프트 패턴들
        prompt_patterns = [
            r'^[^$]*\$ ',  # bash style prompt
            r'^[^>]*> ',   # cmd style prompt
            r'^PS [^>]*> ',  # powershell style prompt
        ]
        
        for pattern in prompt_patterns:
            match = re.search(pattern, line_text)
            if match:
                return line_text[match.end():]
        
        return line_text
    
    def replace_current_line(self, command):
        """현재 라인을 새 명령으로 교체"""
        cursor = self.terminal_output.textCursor()
        cursor.movePosition(QTextCursor.End)
        cursor.select(QTextCursor.LineUnderCursor)
        
        # 프롬프트 부분 유지하고 명령어만 교체
        line_text = cursor.selectedText()
        prompt_part = ""
        
        import re
        prompt_patterns = [
            r'^([^$]*\$ )',
            r'^([^>]*> )',
            r'^(PS [^>]*> )',
        ]
        
        for pattern in prompt_patterns:
            match = re.search(pattern, line_text)
            if match:
                prompt_part = match.group(1)
                break
        
        cursor.insertText(prompt_part + command)
    
    def execute_command(self, command):
        """명령어 실행"""
        if self.process and self.process.state() == QProcess.Running:
            self.process.write(command.encode('utf-8'))


class VSCodeMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("VSCode Style UI - PySide6 with Real Terminal")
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
        
        # 실제 터미널 탭
        self.terminal_widget = TerminalWidget()
        bottom_tabs.addTab(self.terminal_widget, "터미널")
        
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


def main():
    app = QApplication(sys.argv)
    
    # 어플리케이션 스타일 설정
    app.setStyle('Fusion')
    
    window = VSCodeMainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()