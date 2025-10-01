# 🚀 새로운 패널 추가하기 - 완전 가이드

## 📋 패널 시스템 구조

### 기본 개념
- **PanelBase**: 모든 패널의 기본 클래스
- **PanelManager**: 패널 등록 및 관리
- **동적 메뉴**: 패널을 메뉴에서 선택하여 추가
- **탭 시스템**: 좌측, 중앙, 우측, 하단 영역에 탭으로 배치

## 🔧 새 패널 만들기 (단계별)

### 1단계: 기본 패널 클래스 생성

```python
class MyCustomPanel(PanelBase):
    """내가 만든 커스텀 패널"""
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 여기에 UI 요소들 추가
        self.my_widget = QPushButton("내 기능")
        layout.addWidget(self.my_widget)
        
        # 이벤트 연결
        self.my_widget.clicked.connect(self.my_function)
    
    def my_function(self):
        print("내 기능이 실행되었습니다!")
    
    def get_menu_actions(self):
        """이 패널만의 메뉴 액션들"""
        action = QAction("내 액션", self)
        action.triggered.connect(self.my_function)
        return [action]
```

### 2단계: 패널 등록

```python
# main() 함수나 __init__에서
panel_manager.register_panel(MyCustomPanel, "custom")
```

### 3단계: 패널 추가 (3가지 방법)

#### 방법 1: 코드로 직접 추가
```python
self.add_panel_to_tab('MyCustomPanel', "center")
```

#### 방법 2: 메뉴에서 선택
```
패널 메뉴 > 커스텀 > MyCustomPanel 클릭
```

#### 방법 3: 툴바 버튼
```
"패널 추가" 버튼 클릭
```

## 💡 실제 패널 예제들

### 예제 1: 이미지 뷰어 패널

```python
class ImageViewerPanel(PanelBase):
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 파일 선택 버튼
        file_btn = QPushButton("이미지 열기")
        file_btn.clicked.connect(self.open_image)
        layout.addWidget(file_btn)
        
        # 이미지 표시 영역
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("border: 1px solid #3c3c3c;")
        layout.addWidget(self.image_label)
    
    def open_image(self):
        from PySide6.QtWidgets import QFileDialog
        from PySide6.QtGui import QPixmap
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, "이미지 선택", "", 
            "이미지 파일 (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        
        if file_path:
            pixmap = QPixmap(file_path)
            scaled_pixmap = pixmap.scaled(400, 300, Qt.KeepAspectRatio)
            self.image_label.setPixmap(scaled_pixmap)
```

### 예제 2: 웹 브라우저 패널

```python
class WebBrowserPanel(PanelBase):
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # 주소창
        url_layout = QHBoxLayout()
        self.url_edit = QLineEdit("https://www.google.com")
        go_btn = QPushButton("이동")
        go_btn.clicked.connect(self.load_url)
        
        url_layout.addWidget(QLabel("URL:"))
        url_layout.addWidget(self.url_edit)
        url_layout.addWidget(go_btn)
        layout.addLayout(url_layout)
        
        # 웹뷰 (QWebEngineView 필요)
        try:
            from PySide6.QtWebEngineWidgets import QWebEngineView
            self.web_view = QWebEngineView()
            self.web_view.load("https://www.google.com")
            layout.addWidget(self.web_view)
        except ImportError:
            layout.addWidget(QLabel("웹 엔진이 설치되지 않았습니다"))
    
    def load_url(self):
        if hasattr(self, 'web_view'):
            self.web_view.load(self.url_edit.text())
```

### 예제 3: 시스템 모니터 패널

```python
class SystemMonitorPanel(PanelBase):
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # CPU 사용률
        self.cpu_progress = QProgressBar()
        self.cpu_label = QLabel("CPU: 0%")
        layout.addWidget(self.cpu_label)
        layout.addWidget(self.cpu_progress)
        
        # 메모리 사용률
        self.memory_progress = QProgressBar()
        self.memory_label = QLabel("메모리: 0%")
        layout.addWidget(self.memory_label)
        layout.addWidget(self.memory_progress)
        
        # 업데이트 타이머
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(2000)  # 2초마다 업데이트
    
    def update_stats(self):
        try:
            import psutil
            cpu_percent = psutil.cpu_percent()
            memory_percent = psutil.virtual_memory().percent
            
            self.cpu_progress.setValue(int(cpu_percent))
            self.cpu_label.setText(f"CPU: {cpu_percent:.1f}%")
            
            self.memory_progress.setValue(int(memory_percent))
            self.memory_label.setText(f"메모리: {memory_percent:.1f}%")
        except ImportError:
            self.cpu_label.setText("psutil 패키지가 필요합니다")
```

## 📁 파일 구조로 패널 관리

### plugins/ 폴더 생성
```
project/
├── main.py
├── plugins/
│   ├── __init__.py
│   ├── image_viewer.py
│   ├── web_browser.py
│   ├── system_monitor.py
│   └── my_custom_panel.py
```

### 플러그인 자동 로딩 시스템

```python
def load_plugins_from_folder(self, plugin_folder="plugins"):
    """plugins 폴더에서 패널들을 자동 로딩"""
    if not os.path.exists(plugin_folder):
        return
    
    for filename in os.listdir(plugin_folder):
        if filename.endswith('.py') and filename != '__init__.py':
            module_name = filename[:-3]
            file_path = os.path.join(plugin_folder, filename)
            
            # 동적 모듈 import
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # PanelBase를 상속한 클래스 찾기
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if (isinstance(attr, type) and 
                    issubclass(attr, PanelBase) and 
                    attr != PanelBase):
                    self.panel_manager.register_panel(attr, "plugins")
```

## ⚡ 패널 간 통신

### 시그널을 이용한 통신

```python
class DataPanel(PanelBase):
    data_changed = Signal(dict)  # 시그널 정의
    
    def send_data(self):
        data = {"value": 123, "name": "test"}
        self.data_changed.emit(data)

class DisplayPanel(PanelBase):
    def __init__(self, name):
        super().__init__(name)
        # 다른 패널의 시그널 연결 필요
    
    def receive_data(self, data):
        print(f"받은 데이터: {data}")
```

## 🎛️ 패널 설정 저장/로드

```python
class SettingsPanel(PanelBase):
    def save_state(self):
        return {
            'setting1': self.setting1_value,
            'setting2': self.setting2_value
        }
    
    def load_state(self, state):
        self.setting1_value = state.get('setting1', 'default')
        self.setting2_value = state.get('setting2', 'default')
        self.update_ui()
```

## 🔄 패널 업데이트 및 새로고침

```python
class LiveDataPanel(PanelBase):
    def on_activate(self):
        """패널이 활성화될 때 자동 호출"""
        self.start_updates()
    
    def on_deactivate(self):
        """패널이 비활성화될 때 자동 호출"""
        self.stop_updates()
    
    def start_updates(self):
        if hasattr(self, 'timer'):
            self.timer.start()
    
    def stop_updates(self):
        if hasattr(self, 'timer'):
            self.timer.stop()
```

## 🛠️ 새 패널 추가 체크리스트

- [ ] PanelBase 상속
- [ ] setup_ui() 메소드 구현
- [ ] 필요시 get_menu_actions() 구현
- [ ] panel_manager에 등록
- [ ] 카테고리 지정
- [ ] 테스트 및 디버깅

이 시스템을 사용하면 무한히 새로운 기능들을 패널로 추가할 수 있습니다!