# 🚀 확장 가능한 통합 개발 환경 - 플러그인 개발 매뉴얼 v2.0

## 📋 목차
1. [아키텍처 개요](#1-아키텍처-개요)
2. [플러그인 개발 시작하기](#2-플러그인-개발-시작하기)
3. [Clean Architecture 기반 구현](#3-clean-architecture-기반-구현)
4. [MVP 패턴 구현 가이드](#4-mvp-패턴-구현-가이드)
5. [플러그인 라이프사이클 관리](#5-플러그인-라이프사이클-관리)
6. [데이터 서비스 통합](#6-데이터-서비스-통합)
7. [보안 및 권한 관리](#7-보안-및-권한-관리)
8. [이벤트 기반 통신](#8-이벤트-기반-통신)
9. [테스트 및 디버깅](#9-테스트-및-디버깅)
10. [배포 및 업데이트](#10-배포-및-업데이트)

---

## 1. 아키텍처 개요

### 1.1 Clean Architecture 계층 구조

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              Presentation Layer                              │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐              │
│  │      View      │  │   Presenter    │  │   ViewModel    │              │
│  │   (UI 구현)     │  │  (UI 로직)      │  │  (상태 관리)    │              │
│  └────────────────┘  └────────────────┘  └────────────────┘              │
└─────────────────────────────────────────────────────────────────────────────┘
                                      ↕
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Application Layer                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐              │
│  │   Use Cases    │  │   Services     │  │   Commands     │              │
│  │ (비즈니스 흐름) │  │  (앱 서비스)    │  │   (명령 처리)   │              │
│  └────────────────┘  └────────────────┘  └────────────────┘              │
└─────────────────────────────────────────────────────────────────────────────┘
                                      ↕
┌─────────────────────────────────────────────────────────────────────────────┐
│                            Domain Layer                                      │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐              │
│  │    Entities    │  │  Domain Logic  │  │  Interfaces    │              │
│  │   (핵심 모델)   │  │  (도메인 규칙)  │  │   (계약)        │              │
│  └────────────────┘  └────────────────┘  └────────────────┘              │
└─────────────────────────────────────────────────────────────────────────────┘
                                      ↕
┌─────────────────────────────────────────────────────────────────────────────┐
│                        Infrastructure Layer                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐              │
│  │  Repositories  │  │ Data Adapters  │  │External Services│              │
│  │  (데이터 접근)  │  │  (데이터 변환)  │  │   (외부 연동)   │              │
│  └────────────────┘  └────────────────┘  └────────────────┘              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 핵심 설계 원칙

- **의존성 규칙**: 내부 계층은 외부 계층을 알지 못함
- **인터페이스 분리**: 각 계층은 인터페이스로 통신
- **테스트 용이성**: 각 계층 독립적으로 테스트 가능
- **플러그인 격리**: 샌드박스 환경에서 실행

---

## 2. 플러그인 개발 시작하기

### 2.1 플러그인 생성 도구 사용

```bash
# 플러그인 생성 명령
python tools/plugin_generator.py create \
  --name "Advanced Code Editor" \
  --id "com.example.codeeditor" \
  --template "advanced" \
  --author "Your Name"

# 생성되는 구조
advanced-code-editor/
├── manifest.yaml              # 플러그인 매니페스트
├── plugin.py                  # 진입점
├── requirements.txt           # Python 의존성
├── src/
│   ├── __init__.py
│   ├── models/               # Domain Layer
│   │   ├── __init__.py
│   │   ├── entities/         # 도메인 엔티티
│   │   ├── value_objects/    # 값 객체
│   │   └── interfaces/       # 도메인 인터페이스
│   ├── views/                # Presentation Layer
│   │   ├── __init__.py
│   │   ├── widgets/          # UI 위젯
│   │   └── dialogs/          # 다이얼로그
│   ├── presenters/           # Presentation Layer
│   │   ├── __init__.py
│   │   └── editor_presenter.py
│   ├── services/             # Application Layer
│   │   ├── __init__.py
│   │   └── editor_service.py
│   └── repositories/         # Infrastructure Layer
│       ├── __init__.py
│       └── file_repository.py
├── resources/
│   ├── icons/                # 아이콘 리소스
│   ├── styles/               # 스타일시트
│   └── i18n/                 # 다국어 파일
├── tests/
│   ├── unit/                 # 단위 테스트
│   ├── integration/          # 통합 테스트
│   └── fixtures/             # 테스트 픽스처
└── docs/                     # 문서화
```

### 2.2 플러그인 매니페스트 (manifest.yaml)

```yaml
plugin:
  id: "com.example.codeeditor"
  name: "Advanced Code Editor"
  version: "2.0.0"
  description: "Feature-rich code editor with syntax highlighting"
  author: "Your Name"
  license: "MIT"
  homepage: "https://example.com/codeeditor"
  
api:
  minimum: "1.0.0"
  maximum: "2.0.0"

dependencies:
  - id: "com.example.syntax"
    version: ">=1.5.0"
  - id: "com.example.themes"
    version: "^2.0.0"

permissions:
  - filesystem.read
  - filesystem.write
  - network.http
  - database.query

entry_points:
  main: "src.plugin:CodeEditorPlugin"
  
ui:
  panels:
    - id: "editor_panel"
      title: "Code Editor"
      icon: "resources/icons/editor.svg"
      position: "center"
      resizable: true
      closable: true
  
  menu_items:
    - path: "File/New Code File"
      action: "new_file"
      shortcut: "Ctrl+N"
      icon: "resources/icons/new_file.svg"
    - path: "Edit/Format Code"
      action: "format_code"
      shortcut: "Ctrl+Shift+F"
      enabled_condition: "has_active_editor"
  
  toolbar_items:
    - group: "editor_tools"
      position: 3
      items:
        - action: "save_file"
          icon: "resources/icons/save.svg"
          tooltip: "Save current file"
        - action: "run_code"
          icon: "resources/icons/run.svg"
          tooltip: "Run current code"
  
  context_menus:
    - context: "editor_text"
      items:
        - action: "cut"
          label: "Cut"
        - action: "copy"
          label: "Copy"
        - action: "paste"
          label: "Paste"

settings:
  schema:
    type: "object"
    properties:
      font_size:
        type: "integer"
        default: 14
        minimum: 8
        maximum: 32
      tab_size:
        type: "integer"
        default: 4
        minimum: 2
        maximum: 8
      auto_save:
        type: "boolean"
        default: true
      theme:
        type: "string"
        default: "dark"
        enum: ["light", "dark", "high_contrast"]
```

---

## 3. Clean Architecture 기반 구현

### 3.1 Domain Layer (핵심 비즈니스 로직)

#### 3.1.1 엔티티 정의

```python
# src/models/entities/document.py
from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime

@dataclass
class Document:
    """문서 엔티티 - 비즈니스 핵심 모델"""
    id: str
    content: str
    file_path: Optional[str]
    language: str
    encoding: str = "utf-8"
    created_at: datetime = None
    modified_at: datetime = None
    is_dirty: bool = False
    
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now()
        if not self.modified_at:
            self.modified_at = self.created_at
    
    def update_content(self, new_content: str):
        """내용 업데이트"""
        if self.content != new_content:
            self.content = new_content
            self.modified_at = datetime.now()
            self.is_dirty = True
    
    def mark_as_saved(self):
        """저장됨으로 표시"""
        self.is_dirty = False
```

#### 3.1.2 도메인 인터페이스

```python
# src/models/interfaces/i_document_repository.py
from abc import ABC, abstractmethod
from typing import Optional, List
from ..entities.document import Document

class IDocumentRepository(ABC):
    """문서 저장소 인터페이스"""
    
    @abstractmethod
    async def save(self, document: Document) -> Document:
        """문서 저장"""
        pass
    
    @abstractmethod
    async def load(self, file_path: str) -> Optional[Document]:
        """문서 로드"""
        pass
    
    @abstractmethod
    async def delete(self, document_id: str) -> bool:
        """문서 삭제"""
        pass
    
    @abstractmethod
    async def list_recent(self, limit: int = 10) -> List[Document]:
        """최근 문서 목록"""
        pass
```

### 3.2 Application Layer (비즈니스 흐름)

#### 3.2.1 Use Case 구현

```python
# src/services/document_use_cases.py
from typing import Optional
from ..models.entities.document import Document
from ..models.interfaces.i_document_repository import IDocumentRepository

class DocumentUseCases:
    """문서 관련 유스케이스"""
    
    def __init__(self, repository: IDocumentRepository):
        self.repository = repository
    
    async def create_new_document(self, language: str = "python") -> Document:
        """새 문서 생성"""
        import uuid
        
        document = Document(
            id=str(uuid.uuid4()),
            content="",
            file_path=None,
            language=language
        )
        
        # 이벤트 발행
        await self._publish_event("document_created", {
            "document_id": document.id,
            "language": language
        })
        
        return document
    
    async def save_document(self, document: Document, file_path: str) -> Document:
        """문서 저장"""
        if not file_path:
            raise ValueError("File path is required")
        
        document.file_path = file_path
        saved_document = await self.repository.save(document)
        saved_document.mark_as_saved()
        
        # 이벤트 발행
        await self._publish_event("document_saved", {
            "document_id": document.id,
            "file_path": file_path
        })
        
        return saved_document
    
    async def open_document(self, file_path: str) -> Optional[Document]:
        """문서 열기"""
        document = await self.repository.load(file_path)
        
        if document:
            # 이벤트 발행
            await self._publish_event("document_opened", {
                "document_id": document.id,
                "file_path": file_path
            })
        
        return document
    
    async def _publish_event(self, event_type: str, data: dict):
        """이벤트 발행"""
        from core.application.event_mediator import EventMediator
        EventMediator.publish(f"codeeditor.{event_type}", data)
```

### 3.3 Infrastructure Layer (외부 연동)

#### 3.3.1 Repository 구현

```python
# src/repositories/file_document_repository.py
import json
import aiofiles
from typing import Optional, List
from pathlib import Path
from ..models.entities.document import Document
from ..models.interfaces.i_document_repository import IDocumentRepository

class FileDocumentRepository(IDocumentRepository):
    """파일 시스템 기반 문서 저장소"""
    
    def __init__(self, workspace_path: str):
        self.workspace_path = Path(workspace_path)
        self.metadata_file = self.workspace_path / ".codeeditor" / "metadata.json"
        self._ensure_workspace()
    
    def _ensure_workspace(self):
        """작업 공간 확인 및 생성"""
        self.metadata_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.metadata_file.exists():
            self.metadata_file.write_text("{}")
    
    async def save(self, document: Document) -> Document:
        """문서 저장"""
        if not document.file_path:
            raise ValueError("Document must have a file path")
        
        file_path = Path(document.file_path)
        
        # 파일 내용 저장
        async with aiofiles.open(file_path, 'w', encoding=document.encoding) as f:
            await f.write(document.content)
        
        # 메타데이터 업데이트
        await self._update_metadata(document)
        
        return document
    
    async def load(self, file_path: str) -> Optional[Document]:
        """문서 로드"""
        path = Path(file_path)
        if not path.exists():
            return None
        
        # 파일 내용 읽기
        async with aiofiles.open(path, 'r', encoding='utf-8') as f:
            content = await f.read()
        
        # 메타데이터 로드
        metadata = await self._load_metadata(file_path)
        
        return Document(
            id=metadata.get('id', str(path)),
            content=content,
            file_path=file_path,
            language=self._detect_language(file_path),
            encoding=metadata.get('encoding', 'utf-8'),
            created_at=metadata.get('created_at'),
            modified_at=metadata.get('modified_at')
        )
    
    async def delete(self, document_id: str) -> bool:
        """문서 삭제"""
        # 메타데이터에서 문서 찾기
        metadata = await self._load_all_metadata()
        
        for file_path, doc_meta in metadata.items():
            if doc_meta.get('id') == document_id:
                # 파일 삭제
                path = Path(file_path)
                if path.exists():
                    path.unlink()
                
                # 메타데이터 제거
                del metadata[file_path]
                await self._save_all_metadata(metadata)
                
                return True
        
        return False
    
    async def list_recent(self, limit: int = 10) -> List[Document]:
        """최근 문서 목록"""
        metadata = await self._load_all_metadata()
        
        # 수정 시간 기준 정렬
        sorted_items = sorted(
            metadata.items(),
            key=lambda x: x[1].get('modified_at', ''),
            reverse=True
        )[:limit]
        
        documents = []
        for file_path, _ in sorted_items:
            doc = await self.load(file_path)
            if doc:
                documents.append(doc)
        
        return documents
    
    def _detect_language(self, file_path: str) -> str:
        """파일 확장자로 언어 감지"""
        extension_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.cpp': 'cpp',
            '.c': 'c',
            '.cs': 'csharp',
            '.go': 'go',
            '.rs': 'rust'
        }
        
        ext = Path(file_path).suffix.lower()
        return extension_map.get(ext, 'plaintext')
    
    async def _update_metadata(self, document: Document):
        """메타데이터 업데이트"""
        metadata = await self._load_all_metadata()
        
        metadata[document.file_path] = {
            'id': document.id,
            'encoding': document.encoding,
            'created_at': document.created_at.isoformat() if document.created_at else None,
            'modified_at': document.modified_at.isoformat() if document.modified_at else None
        }
        
        await self._save_all_metadata(metadata)
    
    async def _load_metadata(self, file_path: str) -> dict:
        """특정 파일의 메타데이터 로드"""
        all_metadata = await self._load_all_metadata()
        return all_metadata.get(file_path, {})
    
    async def _load_all_metadata(self) -> dict:
        """전체 메타데이터 로드"""
        try:
            async with aiofiles.open(self.metadata_file, 'r') as f:
                content = await f.read()
                return json.loads(content)
        except:
            return {}
    
    async def _save_all_metadata(self, metadata: dict):
        """전체 메타데이터 저장"""
        async with aiofiles.open(self.metadata_file, 'w') as f:
            await f.write(json.dumps(metadata, indent=2))
```

---

## 4. MVP 패턴 구현 가이드

### 4.1 View 구현

```python
# src/views/editor_view.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QToolBar
from PyQt6.QtCore import pyqtSignal
from abc import ABC, abstractmethod
from typing import Dict, Any

class IEditorView(ABC):
    """에디터 뷰 인터페이스"""
    
    @abstractmethod
    def set_presenter(self, presenter: 'IPresenter') -> None:
        pass
    
    @abstractmethod
    def show_document(self, content: str, language: str) -> None:
        pass
    
    @abstractmethod
    def get_content(self) -> str:
        pass
    
    @abstractmethod
    def show_error(self, message: str) -> None:
        pass
    
    @abstractmethod
    def update_status(self, status: str) -> None:
        pass

class EditorView(QWidget, IEditorView):
    """코드 에디터 뷰 구현"""
    
    # 시그널 정의
    content_changed = pyqtSignal(str)
    save_requested = pyqtSignal()
    format_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.presenter = None
        self._init_ui()
    
    def _init_ui(self):
        """UI 초기화"""
        layout = QVBoxLayout(self)
        
        # 툴바
        self.toolbar = QToolBar()
        layout.addWidget(self.toolbar)
        
        # 코드 에디터 위젯
        from .widgets.code_editor_widget import CodeEditorWidget
        self.editor = CodeEditorWidget()
        layout.addWidget(self.editor)
        
        # 상태바
        from .widgets.status_widget import StatusWidget
        self.status_widget = StatusWidget()
        layout.addWidget(self.status_widget)
        
        # 시그널 연결
        self._connect_signals()
    
    def _connect_signals(self):
        """내부 시그널 연결"""
        self.editor.textChanged.connect(self._on_text_changed)
    
    def set_presenter(self, presenter: 'IPresenter') -> None:
        """프레젠터 설정"""
        self.presenter = presenter
        
        # 프레젠터에 뷰 이벤트 연결
        self.content_changed.connect(presenter.on_content_changed)
        self.save_requested.connect(presenter.on_save_requested)
        self.format_requested.connect(presenter.on_format_requested)
    
    def show_document(self, content: str, language: str) -> None:
        """문서 표시"""
        self.editor.set_content(content)
        self.editor.set_language(language)
    
    def get_content(self) -> str:
        """현재 내용 반환"""
        return self.editor.get_content()
    
    def show_error(self, message: str) -> None:
        """에러 메시지 표시"""
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.critical(self, "Error", message)
    
    def update_status(self, status: str) -> None:
        """상태 업데이트"""
        self.status_widget.set_status(status)
    
    def _on_text_changed(self):
        """텍스트 변경 시 처리"""
        if self.presenter:
            self.content_changed.emit(self.editor.get_content())
```

### 4.2 Presenter 구현

```python
# src/presenters/editor_presenter.py
from abc import ABC, abstractmethod
from typing import Optional
from ..models.entities.document import Document
from ..services.document_use_cases import DocumentUseCases
from ..views.editor_view import IEditorView

class IPresenter(ABC):
    """프레젠터 인터페이스"""
    
    @abstractmethod
    def initialize(self) -> None:
        pass
    
    @abstractmethod
    def on_content_changed(self, content: str) -> None:
        pass
    
    @abstractmethod
    def on_save_requested(self) -> None:
        pass
    
    @abstractmethod
    def on_format_requested(self) -> None:
        pass

class EditorPresenter(IPresenter):
    """에디터 프레젠터 - View와 Model 중재"""
    
    def __init__(self, view: IEditorView, use_cases: DocumentUseCases):
        self.view = view
        self.use_cases = use_cases
        self.current_document: Optional[Document] = None
        
        # 뷰에 프레젠터 설정
        self.view.set_presenter(self)
    
    def initialize(self) -> None:
        """프레젠터 초기화"""
        # 초기 상태 설정
        self.view.update_status("Ready")
    
    async def create_new_document(self, language: str = "python"):
        """새 문서 생성"""
        try:
            self.current_document = await self.use_cases.create_new_document(language)
            self.view.show_document("", language)
            self.view.update_status("New document created")
        except Exception as e:
            self.view.show_error(f"Failed to create document: {str(e)}")
    
    async def open_document(self, file_path: str):
        """문서 열기"""
        try:
            document = await self.use_cases.open_document(file_path)
            if document:
                self.current_document = document
                self.view.show_document(document.content, document.language)
                self.view.update_status(f"Opened: {file_path}")
            else:
                self.view.show_error(f"File not found: {file_path}")
        except Exception as e:
            self.view.show_error(f"Failed to open document: {str(e)}")
    
    def on_content_changed(self, content: str) -> None:
        """내용 변경 처리"""
        if self.current_document:
            self.current_document.update_content(content)
            status = "Modified" if self.current_document.is_dirty else "Saved"
            self.view.update_status(status)
    
    async def on_save_requested(self) -> None:
        """저장 요청 처리"""
        if not self.current_document:
            self.view.show_error("No document to save")
            return
        
        if not self.current_document.file_path:
            # 파일 경로 선택 다이얼로그
            from PyQt6.QtWidgets import QFileDialog
            file_path, _ = QFileDialog.getSaveFileName(
                None,
                "Save File",
                "",
                "Python Files (*.py);;All Files (*)"
            )
            
            if not file_path:
                return
            
            self.current_document.file_path = file_path
        
        try:
            await self.use_cases.save_document(
                self.current_document,
                self.current_document.file_path
            )
            self.view.update_status(f"Saved: {self.current_document.file_path}")
        except Exception as e:
            self.view.show_error(f"Failed to save: {str(e)}")
    
    async def on_format_requested(self) -> None:
        """포맷 요청 처리"""
        if not self.current_document:
            return
        
        try:
            # 포맷 서비스 호출
            from core.application.service_locator import ServiceLocator
            format_service = ServiceLocator.get_service('FormatService')
            
            formatted_content = await format_service.format_code(
                self.current_document.content,
                self.current_document.language
            )
            
            self.current_document.update_content(formatted_content)
            self.view.show_document(formatted_content, self.current_document.language)
            self.view.update_status("Code formatted")
        except Exception as e:
            self.view.show_error(f"Format failed: {str(e)}")
```

### 4.3 플러그인 메인 클래스

```python
# src/plugin.py
from core.domain.interfaces.i_plugin import IPlugin
from core.presentation.ui.base_panel import PanelBase
from .views.editor_view import EditorView
from .presenters.editor_presenter import EditorPresenter
from .services.document_use_cases import DocumentUseCases
from .repositories.file_document_repository import FileDocumentRepository

class CodeEditorPlugin(IPlugin):
    """코드 에디터 플러그인"""
    
    def __init__(self):
        super().__init__()
        self.metadata = {
            'id': 'com.example.codeeditor',
            'name': 'Advanced Code Editor',
            'version': '2.0.0'
        }
        
        # 컴포넌트 초기화
        self._init_components()
    
    def _init_components(self):
        """컴포넌트 초기화"""
        # Infrastructure
        self.repository = FileDocumentRepository("./workspace")
        
        # Application
        self.use_cases = DocumentUseCases(self.repository)
        
        # Presentation
        self.view = EditorView()
        self.presenter = EditorPresenter(self.view, self.use_cases)
    
    def initialize(self, context: 'PluginContext') -> None:
        """플러그인 초기화"""
        self.context = context
        
        # 서비스 등록
        self._register_services()
        
        # 액션 등록
        self._register_actions()
        
        # 이벤트 구독
        self._subscribe_events()
    
    def _register_services(self):
        """서비스 등록"""
        # 에디터 서비스를 다른 플러그인이 사용할 수 있도록 등록
        self.context.services.register(
            'CodeEditorService',
            self.use_cases
        )
    
    def _register_actions(self):
        """액션 등록"""
        actions = {
            'new_file': {
                'handler': lambda: self._run_async(self.presenter.create_new_document()),
                'enabled_condition': lambda: True
            },
            'save_file': {
                'handler': lambda: self._run_async(self.presenter.on_save_requested()),
                'enabled_condition': lambda: self.presenter.current_document is not None
            },
            'format_code': {
                'handler': lambda: self._run_async(self.presenter.on_format_requested()),
                'enabled_condition': lambda: self.presenter.current_document is not None
            }
        }
        
        for action_id, config in actions.items():
            self.context.services.get('ActionRegistry').register_action(
                self.metadata['id'],
                action_id,
                **config
            )
    
    def _subscribe_events(self):
        """이벤트 구독"""
        # 파일 열기 이벤트 구독
        self.context.events.subscribe(
            'file.open_request',
            lambda data: self._run_async(
                self.presenter.open_document(data['file_path'])
            )
        )
    
    def activate(self) -> None:
        """플러그인 활성화"""
        self.presenter.initialize()
    
    def deactivate(self) -> None:
        """플러그인 비활성화"""
        # 저장되지 않은 문서 처리
        if self.presenter.current_document and self.presenter.current_document.is_dirty:
            # 저장 프롬프트 표시
            pass
    
    def cleanup(self) -> None:
        """리소스 정리"""
        # 열려있는 파일 핸들 닫기
        # 임시 파일 삭제
        pass
    
    def create_panel(self) -> PanelBase:
        """패널 생성"""
        return self.view
    
    def _run_async(self, coro):
        """비동기 코루틴 실행"""
        import asyncio
        from PyQt6.QtCore import QTimer
        
        def run():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(coro)
            loop.close()
        
        QTimer.singleShot(0, run)
```

---

## 5. 플러그인 라이프사이클 관리

### 5.1 라이프사이클 상태

```python
from enum import Enum

class PluginState(Enum):
    """플러그인 상태"""
    DISCOVERED = "discovered"      # 발견됨
    VALIDATED = "validated"        # 검증됨
    LOADED = "loaded"             # 로드됨
    INITIALIZED = "initialized"    # 초기화됨
    ACTIVE = "active"             # 활성
    SUSPENDED = "suspended"        # 일시 중지
    STOPPING = "stopping"          # 종료 중
    UNLOADED = "unloaded"         # 언로드됨
    FAILED = "failed"             # 실패
```

### 5.2 라이프사이클 이벤트 처리

```python
class PluginLifecycleManager:
    """플러그인 라이프사이클 관리자"""
    
    def __init__(self):
        self.plugins = {}
        self.state_transitions = {
            PluginState.DISCOVERED: [PluginState.VALIDATED, PluginState.FAILED],
            PluginState.VALIDATED: [PluginState.LOADED, PluginState.FAILED],
            PluginState.LOADED: [PluginState.INITIALIZED, PluginState.FAILED],
            PluginState.INITIALIZED: [PluginState.ACTIVE, PluginState.FAILED],
            PluginState.ACTIVE: [PluginState.SUSPENDED, PluginState.STOPPING],
            PluginState.SUSPENDED: [PluginState.ACTIVE, PluginState.STOPPING],
            PluginState.STOPPING: [PluginState.UNLOADED, PluginState.FAILED],
            PluginState.FAILED: [PluginState.UNLOADED],
            PluginState.UNLOADED: []
        }
    
    async def transition_plugin(self, plugin_id: str, target_state: PluginState):
        """플러그인 상태 전환"""
        current_state = self.get_plugin_state(plugin_id)
        
        # 유효한 전환인지 확인
        if target_state not in self.state_transitions.get(current_state, []):
            raise ValueError(
                f"Invalid transition from {current_state} to {target_state}"
            )
        
        # 전환 전 이벤트
        await self._emit_event(f"plugin.{plugin_id}.before_{target_state.value}")
        
        try:
            # 상태별 처리
            if target_state == PluginState.VALIDATED:
                await self._validate_plugin(plugin_id)
            elif target_state == PluginState.LOADED:
                await self._load_plugin(plugin_id)
            elif target_state == PluginState.INITIALIZED:
                await self._initialize_plugin(plugin_id)
            elif target_state == PluginState.ACTIVE:
                await self._activate_plugin(plugin_id)
            elif target_state == PluginState.SUSPENDED:
                await self._suspend_plugin(plugin_id)
            elif target_state == PluginState.STOPPING:
                await self._stop_plugin(plugin_id)
            elif target_state == PluginState.UNLOADED:
                await self._unload_plugin(plugin_id)
            
            # 상태 업데이트
            self.plugins[plugin_id]['state'] = target_state
            
            # 전환 후 이벤트
            await self._emit_event(f"plugin.{plugin_id}.after_{target_state.value}")
            
        except Exception as e:
            # 실패 상태로 전환
            self.plugins[plugin_id]['state'] = PluginState.FAILED
            self.plugins[plugin_id]['error'] = str(e)
            raise
```

---

## 6. 데이터 서비스 통합

### 6.1 통합 데이터 서비스 인터페이스

```python
# core/domain/interfaces/i_data_service.py
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

class IDataService(ABC):
    """통합 데이터 서비스 인터페이스"""
    
    @abstractmethod
    async def connect(self, config: Dict[str, Any]) -> None:
        """서비스 연결"""
        pass
    
    @abstractmethod
    async def disconnect(self) -> None:
        """서비스 연결 해제"""
        pass
    
    @abstractmethod
    async def execute(self, query: 'Query') -> 'Result':
        """쿼리 실행"""
        pass
    
    @abstractmethod
    async def transaction(self) -> 'ITransaction':
        """트랜잭션 시작"""
        pass
```

### 6.2 데이터 어댑터 구현

```python
# src/infrastructure/data_adapters/mysql_adapter.py
import aiomysql
from typing import Dict, Any, Optional
from core.domain.interfaces.i_data_service import IDataService

class MySQLAdapter(IDataService):
    """MySQL 데이터 어댑터"""
    
    def __init__(self):
        self.pool: Optional[aiomysql.Pool] = None
        self.config = {}
    
    async def connect(self, config: Dict[str, Any]) -> None:
        """MySQL 연결"""
        self.config = config
        self.pool = await aiomysql.create_pool(
            host=config['host'],
            port=config.get('port', 3306),
            user=config['user'],
            password=config['password'],
            db=config['database'],
            minsize=config.get('min_connections', 5),
            maxsize=config.get('max_connections', 20),
            echo=config.get('debug', False)
        )
    
    async def disconnect(self) -> None:
        """연결 해제"""
        if self.pool:
            self.pool.close()
            await self.pool.wait_closed()
    
    async def execute(self, query: 'Query') -> 'Result':
        """쿼리 실행"""
        async with self.pool.acquire() as conn:
            async with conn.cursor(aiomysql.DictCursor) as cursor:
                await cursor.execute(query.sql, query.params)
                
                if query.type == 'SELECT':
                    rows = await cursor.fetchall()
                    return Result(rows=rows, affected_rows=0)
                else:
                    await conn.commit()
                    return Result(rows=[], affected_rows=cursor.rowcount)
    
    async def transaction(self) -> 'MySQLTransaction':
        """트랜잭션 시작"""
        conn = await self.pool.acquire()
        await conn.begin()
        return MySQLTransaction(conn)
```

### 6.3 플러그인에서 데이터 서비스 사용

```python
class DataAwarePlugin(IPlugin):
    """데이터 서비스를 사용하는 플러그인 예제"""
    
    async def initialize(self, context: 'PluginContext') -> None:
        """플러그인 초기화"""
        # 권한 확인
        if not context.check_permission('database.query'):
            raise PermissionError("Database access not granted")
        
        # 데이터 서비스 획득
        self.data_service = context.get_service('DataService')
        
        # MySQL 어댑터 설정
        await self.data_service.connect_adapter('mysql', {
            'host': 'localhost',
            'user': 'plugin_user',
            'password': 'secure_password',
            'database': 'plugin_db'
        })
    
    async def fetch_user_data(self, user_id: int):
        """사용자 데이터 조회"""
        query = Query(
            sql="SELECT * FROM users WHERE id = %s",
            params=[user_id],
            type='SELECT'
        )
        
        result = await self.data_service.execute('mysql', query)
        return result.rows[0] if result.rows else None
    
    async def save_user_settings(self, user_id: int, settings: dict):
        """사용자 설정 저장"""
        async with self.data_service.transaction('mysql') as tx:
            try:
                # 기존 설정 삭제
                await tx.execute(Query(
                    sql="DELETE FROM user_settings WHERE user_id = %s",
                    params=[user_id],
                    type='DELETE'
                ))
                
                # 새 설정 저장
                for key, value in settings.items():
                    await tx.execute(Query(
                        sql="INSERT INTO user_settings (user_id, key, value) VALUES (%s, %s, %s)",
                        params=[user_id, key, json.dumps(value)],
                        type='INSERT'
                    ))
                
                await tx.commit()
            except Exception as e:
                await tx.rollback()
                raise
```

---

## 7. 보안 및 권한 관리

### 7.1 플러그인 샌드박스

```python
# core/infrastructure/security/plugin_sandbox.py
import multiprocessing
import resource
import os
from typing import Dict, Any

class PluginSandbox:
    """플러그인 샌드박스 환경"""
    
    def __init__(self, plugin_id: str, permissions: List[str]):
        self.plugin_id = plugin_id
        self.permissions = permissions
        self.process = None
        self.ipc_queue = multiprocessing.Queue()
    
    def start(self):
        """샌드박스 프로세스 시작"""
        self.process = multiprocessing.Process(
            target=self._run_sandboxed,
            args=(self.plugin_id, self.permissions, self.ipc_queue)
        )
        self.process.start()
    
    @staticmethod
    def _run_sandboxed(plugin_id: str, permissions: List[str], ipc_queue):
        """샌드박스 환경에서 실행"""
        # 리소스 제한 설정
        resource.setrlimit(resource.RLIMIT_CPU, (50, 50))  # CPU 50초
        resource.setrlimit(resource.RLIMIT_AS, (512 * 1024 * 1024, 512 * 1024 * 1024))  # 512MB RAM
        
        # 파일 시스템 접근 제한
        if 'filesystem.write' not in permissions:
            # 쓰기 권한이 없으면 읽기 전용으로 설정
            os.chmod = lambda *args: None
            os.remove = lambda *args: None
            os.rename = lambda *args: None
        
        # 네트워크 접근 제한
        if 'network.http' not in permissions:
            # HTTP 요청 차단
            import socket
            socket.socket = lambda *args: None
        
        # 플러그인 로드 및 실행
        try:
            # 동적 import
            module = __import__(f"plugins.{plugin_id}.plugin", fromlist=[''])
            plugin_class = getattr(module, 'Plugin')
            plugin = plugin_class()
            
            # IPC를 통한 통신
            while True:
                command = ipc_queue.get()
                if command['type'] == 'execute':
                    result = plugin.execute(command['method'], command['args'])
                    ipc_queue.put({'result': result})
                elif command['type'] == 'stop':
                    break
        except Exception as e:
            ipc_queue.put({'error': str(e)})
```

### 7.2 권한 검사 시스템

```python
# core/infrastructure/security/permission_manager.py
from typing import List, Dict, Callable
import fnmatch

class PermissionManager:
    """권한 관리자"""
    
    def __init__(self):
        self.permissions = {
            'filesystem.read': {
                'description': '파일 시스템 읽기',
                'validator': self._validate_filesystem_read
            },
            'filesystem.write': {
                'description': '파일 시스템 쓰기',
                'validator': self._validate_filesystem_write
            },
            'network.http': {
                'description': 'HTTP 네트워크 접근',
                'validator': self._validate_network_http
            },
            'database.query': {
                'description': '데이터베이스 쿼리',
                'validator': self._validate_database_query
            },
            'system.execute': {
                'description': '시스템 명령 실행',
                'validator': self._validate_system_execute
            }
        }
    
    def check_permission(self, plugin_id: str, permission: str, context: Dict = None) -> bool:
        """권한 확인"""
        plugin_permissions = self._get_plugin_permissions(plugin_id)
        
        if permission not in plugin_permissions:
            return False
        
        # 추가 검증
        if permission in self.permissions:
            validator = self.permissions[permission].get('validator')
            if validator and context:
                return validator(plugin_id, context)
        
        return True
    
    def _validate_filesystem_read(self, plugin_id: str, context: Dict) -> bool:
        """파일 읽기 권한 검증"""
        file_path = context.get('path', '')
        allowed_patterns = self._get_allowed_paths(plugin_id, 'read')
        
        for pattern in allowed_patterns:
            if fnmatch.fnmatch(file_path, pattern):
                return True
        
        return False
    
    def _validate_filesystem_write(self, plugin_id: str, context: Dict) -> bool:
        """파일 쓰기 권한 검증"""
        file_path = context.get('path', '')
        allowed_patterns = self._get_allowed_paths(plugin_id, 'write')
        
        # 시스템 디렉토리 쓰기 금지
        system_dirs = ['/system', '/usr', 'C:\\Windows']
        for sys_dir in system_dirs:
            if file_path.startswith(sys_dir):
                return False
        
        for pattern in allowed_patterns:
            if fnmatch.fnmatch(file_path, pattern):
                return True
        
        return False
    
    def _validate_network_http(self, plugin_id: str, context: Dict) -> bool:
        """네트워크 접근 권한 검증"""
        url = context.get('url', '')
        allowed_domains = self._get_allowed_domains(plugin_id)
        
        from urllib.parse import urlparse
        parsed = urlparse(url)
        
        for domain in allowed_domains:
            if fnmatch.fnmatch(parsed.netloc, domain):
                return True
        
        return False
    
    def _validate_database_query(self, plugin_id: str, context: Dict) -> bool:
        """데이터베이스 쿼리 권한 검증"""
        query = context.get('query', '')
        
        # 위험한 쿼리 패턴 검사
        dangerous_patterns = ['DROP', 'TRUNCATE', 'DELETE FROM']
        for pattern in dangerous_patterns:
            if pattern in query.upper():
                # 추가 확인 필요
                return self._requires_elevated_permission(plugin_id)
        
        return True
    
    def _validate_system_execute(self, plugin_id: str, context: Dict) -> bool:
        """시스템 명령 실행 권한 검증"""
        # 매우 제한적으로 허용
        return self._is_trusted_plugin(plugin_id)
```

---

## 8. 이벤트 기반 통신

### 8.1 이벤트 버스 구현

```python
# core/application/event_bus.py
from typing import Dict, List, Callable, Any
import asyncio
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Event:
    """이벤트 데이터 클래스"""
    type: str
    source: str
    data: Dict[str, Any]
    timestamp: datetime = None
    
    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now()

class EventBus:
    """중앙 이벤트 버스"""
    
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}
        self.event_queue = asyncio.Queue()
        self.running = False
    
    async def start(self):
        """이벤트 버스 시작"""
        self.running = True
        asyncio.create_task(self._process_events())
    
    async def stop(self):
        """이벤트 버스 중지"""
        self.running = False
    
    def subscribe(self, event_type: str, handler: Callable, filter_func: Callable = None):
        """이벤트 구독"""
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        
        subscription = {
            'handler': handler,
            'filter': filter_func
        }
        self.subscribers[event_type].append(subscription)
    
    def unsubscribe(self, event_type: str, handler: Callable):
        """이벤트 구독 해제"""
        if event_type in self.subscribers:
            self.subscribers[event_type] = [
                sub for sub in self.subscribers[event_type]
                if sub['handler'] != handler
            ]
    
    async def publish(self, event: Event):
        """이벤트 발행"""
        await self.event_queue.put(event)
    
    async def _process_events(self):
        """이벤트 처리 루프"""
        while self.running:
            try:
                event = await asyncio.wait_for(
                    self.event_queue.get(),
                    timeout=0.1
                )
                
                # 와일드카드 구독자 처리
                await self._notify_subscribers('*', event)
                
                # 특정 이벤트 구독자 처리
                await self._notify_subscribers(event.type, event)
                
            except asyncio.TimeoutError:
                continue
            except Exception as e:
                # 로깅
                print(f"Event processing error: {e}")
    
    async def _notify_subscribers(self, event_type: str, event: Event):
        """구독자에게 알림"""
        if event_type not in self.subscribers:
            return
        
        for subscription in self.subscribers[event_type]:
            # 필터 확인
            if subscription['filter'] and not subscription['filter'](event):
                continue
            
            # 핸들러 실행
            handler = subscription['handler']
            if asyncio.iscoroutinefunction(handler):
                await handler(event)
            else:
                handler(event)
```

### 8.2 플러그인 간 이벤트 통신

```python
class PluginEventMediator:
    """플러그인 간 이벤트 중재자"""
    
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.plugin_subscriptions = {}
    
    def register_plugin(self, plugin_id: str):
        """플러그인 등록"""
        self.plugin_subscriptions[plugin_id] = []
    
    def unregister_plugin(self, plugin_id: str):
        """플러그인 등록 해제"""
        # 모든 구독 해제
        for subscription in self.plugin_subscriptions.get(plugin_id, []):
            self.event_bus.unsubscribe(
                subscription['event_type'],
                subscription['handler']
            )
        
        del self.plugin_subscriptions[plugin_id]
    
    def subscribe(self, plugin_id: str, event_pattern: str, handler: Callable):
        """플러그인 이벤트 구독"""
        # 권한 확인
        if not self._can_subscribe(plugin_id, event_pattern):
            raise PermissionError(f"Plugin {plugin_id} cannot subscribe to {event_pattern}")
        
        # 필터 함수 생성
        def filter_func(event: Event) -> bool:
            # 플러그인이 자신의 이벤트는 받지 않음
            if event.source == plugin_id:
                return False
            
            # 패턴 매칭
            return fnmatch.fnmatch(event.type, event_pattern)
        
        # 구독 등록
        self.event_bus.subscribe(event_pattern, handler, filter_func)
        
        # 기록
        self.plugin_subscriptions[plugin_id].append({
            'event_type': event_pattern,
            'handler': handler
        })
    
    async def publish(self, plugin_id: str, event_type: str, data: Dict[str, Any]):
        """플러그인 이벤트 발행"""
        # 권한 확인
        if not self._can_publish(plugin_id, event_type):
            raise PermissionError(f"Plugin {plugin_id} cannot publish {event_type}")
        
        # 이벤트 생성
        event = Event(
            type=event_type,
            source=plugin_id,
            data=data
        )
        
        # 발행
        await self.event_bus.publish(event)
    
    def _can_subscribe(self, plugin_id: str, event_pattern: str) -> bool:
        """구독 권한 확인"""
        # 시스템 이벤트는 특별 권한 필요
        if event_pattern.startswith('system.'):
            return self._has_system_permission(plugin_id)
        
        return True
    
    def _can_publish(self, plugin_id: str, event_type: str) -> bool:
        """발행 권한 확인"""
        # 시스템 이벤트는 발행 불가
        if event_type.startswith('system.'):
            return False
        
        # 다른 플러그인 네임스페이스 사용 불가
        if '.' in event_type:
            namespace = event_type.split('.')[0]
            if namespace != plugin_id and namespace != 'common':
                return False
        
        return True
```

---

## 9. 테스트 및 디버깅

### 9.1 플러그인 테스트 프레임워크

```python
# tests/plugin_test_base.py
import pytest
from unittest.mock import Mock, AsyncMock
from typing import Dict, Any

class PluginTestBase:
    """플러그인 테스트 베이스 클래스"""
    
    @pytest.fixture
    def mock_context(self):
        """모의 플러그인 컨텍스트"""
        context = Mock()
        
        # 서비스 로케이터 모킹
        context.services = Mock()
        context.services.get = Mock(side_effect=self._get_mock_service)
        context.services.register = Mock()
        
        # 이벤트 버스 모킹
        context.events = Mock()
        context.events.publish = AsyncMock()
        context.events.subscribe = Mock()
        
        # 권한 관리자 모킹
        context.permissions = Mock()
        context.permissions.has_permission = Mock(return_value=True)
        
        return context
    
    def _get_mock_service(self, service_name: str):
        """모의 서비스 반환"""
        services = {
            'ActionRegistry': self._create_mock_action_registry(),
            'MenuManager': self._create_mock_menu_manager(),
            'NotificationService': self._create_mock_notification_service()
        }
        return services.get(service_name, Mock())
    
    def _create_mock_action_registry(self):
        """모의 액션 레지스트리"""
        registry = Mock()
        registry.register_action = Mock()
        registry.get_action = Mock()
        return registry
    
    def _create_mock_menu_manager(self):
        """모의 메뉴 관리자"""
        manager = Mock()
        manager.register_menu = Mock()
        manager.set_action_enabled = Mock()
        return manager
    
    def _create_mock_notification_service(self):
        """모의 알림 서비스"""
        service = Mock()
        service.show = Mock()
        return service
```

### 9.2 단위 테스트 예제

```python
# tests/test_code_editor_plugin.py
import pytest
from plugins.code_editor.plugin import CodeEditorPlugin
from tests.plugin_test_base import PluginTestBase

class TestCodeEditorPlugin(PluginTestBase):
    """코드 에디터 플러그인 테스트"""
    
    @pytest.fixture
    def plugin(self, mock_context):
        """플러그인 인스턴스"""
        plugin = CodeEditorPlugin()
        plugin.initialize(mock_context)
        return plugin
    
    def test_plugin_metadata(self, plugin):
        """플러그인 메타데이터 테스트"""
        assert plugin.metadata['id'] == 'com.example.codeeditor'
        assert plugin.metadata['name'] == 'Advanced Code Editor'
        assert plugin.metadata['version'] == '2.0.0'
    
    @pytest.mark.asyncio
    async def test_create_new_document(self, plugin):
        """새 문서 생성 테스트"""
        # Given
        plugin.presenter.view = Mock()
        
        # When
        await plugin.presenter.create_new_document('python')
        
        # Then
        assert plugin.presenter.current_document is not None
        assert plugin.presenter.current_document.language == 'python'
        plugin.presenter.view.show_document.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_save_document(self, plugin):
        """문서 저장 테스트"""
        # Given
        await plugin.presenter.create_new_document()
        plugin.presenter.current_document.update_content("print('Hello')")
        
        # When
        plugin.presenter.current_document.file_path = "/tmp/test.py"
        await plugin.presenter.on_save_requested()
        
        # Then
        assert not plugin.presenter.current_document.is_dirty
        plugin.presenter.view.update_status.assert_called_with("Saved: /tmp/test.py")
    
    def test_permission_check(self, plugin, mock_context):
        """권한 확인 테스트"""
        # Given
        mock_context.permissions.has_permission.return_value = False
        
        # When/Then
        with pytest.raises(PermissionError):
            plugin.initialize(mock_context)
```

### 9.3 통합 테스트

```python
# tests/integration/test_plugin_integration.py
import pytest
import asyncio
from core.application.plugin_manager import PluginManager
from core.application.event_bus import EventBus

class TestPluginIntegration:
    """플러그인 통합 테스트"""
    
    @pytest.fixture
    async def plugin_manager(self):
        """플러그인 관리자"""
        event_bus = EventBus()
        await event_bus.start()
        
        manager = PluginManager(event_bus)
        yield manager
        
        await event_bus.stop()
    
    @pytest.mark.asyncio
    async def test_plugin_loading_and_communication(self, plugin_manager):
        """플러그인 로딩 및 통신 테스트"""
        # 플러그인 로드
        await plugin_manager.load_plugin('com.example.codeeditor')
        await plugin_manager.load_plugin('com.example.filebrowser')
        
        # 이벤트 발행/구독 테스트
        received_events = []
        
        def event_handler(event):
            received_events.append(event)
        
        # 코드 에디터가 파일 열기 이벤트 구독
        plugin_manager.event_mediator.subscribe(
            'com.example.codeeditor',
            'filebrowser.file_selected',
            event_handler
        )
        
        # 파일 브라우저가 이벤트 발행
        await plugin_manager.event_mediator.publish(
            'com.example.filebrowser',
            'filebrowser.file_selected',
            {'file_path': '/path/to/file.py'}
        )
        
        # 이벤트 처리 대기
        await asyncio.sleep(0.1)
        
        # 검증
        assert len(received_events) == 1
        assert received_events[0].data['file_path'] == '/path/to/file.py'
```

### 9.4 디버깅 도구

```python
# tools/plugin_debugger.py
class PluginDebugger:
    """플러그인 디버거"""
    
    def __init__(self, plugin_id: str):
        self.plugin_id = plugin_id
        self.breakpoints = []
        self.watch_list = []
        self.call_stack = []
    
    def set_breakpoint(self, file_path: str, line_number: int):
        """브레이크포인트 설정"""
        self.breakpoints.append({
            'file': file_path,
            'line': line_number,
            'enabled': True
        })
    
    def watch_variable(self, variable_name: str):
        """변수 감시"""
        self.watch_list.append(variable_name)
    
    def trace_method_calls(self, class_name: str):
        """메서드 호출 추적"""
        import functools
        import inspect
        
        def trace_decorator(method):
            @functools.wraps(method)
            def wrapper(*args, **kwargs):
                # 호출 스택에 추가
                self.call_stack.append({
                    'class': class_name,
                    'method': method.__name__,
                    'args': args[1:],  # self 제외
                    'kwargs': kwargs
                })
                
                # 메서드 실행
                result = method(*args, **kwargs)
                
                # 결과 기록
                self.call_stack[-1]['result'] = result
                
                return result
            
            return wrapper
        
        return trace_decorator
    
    def get_debug_info(self) -> Dict[str, Any]:
        """디버그 정보 반환"""
        return {
            'plugin_id': self.plugin_id,
            'breakpoints': self.breakpoints,
            'watch_list': self.watch_list,
            'call_stack': self.call_stack[-10:]  # 최근 10개
        }
```

---

## 10. 배포 및 업데이트

### 10.1 플러그인 패키징

```python
# tools/plugin_packager.py
import zipfile
import hashlib
import json
from pathlib import Path
from typing import Dict, List

class PluginPackager:
    """플러그인 패키징 도구"""
    
    def __init__(self):
        self.required_files = ['manifest.yaml', 'plugin.py']
        self.excluded_patterns = [
            '*.pyc', '__pycache__', '.git', '.pytest_cache',
            '*.log', '*.tmp', '.DS_Store'
        ]
    
    def package_plugin(self, plugin_dir: str, output_dir: str) -> str:
        """플러그인 패키징"""
        plugin_path = Path(plugin_dir)
        
        # 매니페스트 검증
        manifest = self._validate_manifest(plugin_path)
        
        # 버전 정보
        plugin_id = manifest['plugin']['id']
        version = manifest['plugin']['version']
        
        # 패키지 파일명
        package_name = f"{plugin_id}-{version}.plugin"
        package_path = Path(output_dir) / package_name
        
        # ZIP 생성
        with zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            # 파일 추가
            for file_path in self._get_plugin_files(plugin_path):
                arcname = file_path.relative_to(plugin_path)
                zf.write(file_path, arcname)
            
            # 메타데이터 추가
            metadata = {
                'packaged_at': datetime.now().isoformat(),
                'checksum': self._calculate_checksum(plugin_path),
                'files': [str(p.relative_to(plugin_path)) 
                         for p in self._get_plugin_files(plugin_path)]
            }
            zf.writestr('PACKAGE_INFO.json', json.dumps(metadata, indent=2))
        
        # 서명 생성 (옵션)
        self._sign_package(package_path)
        
        return str(package_path)
    
    def _validate_manifest(self, plugin_path: Path) -> dict:
        """매니페스트 검증"""
        import yaml
        
        manifest_path = plugin_path / 'manifest.yaml'
        if not manifest_path.exists():
            raise FileNotFoundError("manifest.yaml not found")
        
        with open(manifest_path, 'r') as f:
            manifest = yaml.safe_load(f)
        
        # 필수 필드 검증
        required_fields = [
            'plugin.id', 'plugin.name', 'plugin.version',
            'api.minimum', 'entry_points.main'
        ]
        
        for field in required_fields:
            if not self._get_nested_value(manifest, field):
                raise ValueError(f"Missing required field: {field}")
        
        return manifest
    
    def _get_plugin_files(self, plugin_path: Path) -> List[Path]:
        """플러그인 파일 목록"""
        files = []
        
        for file_path in plugin_path.rglob('*'):
            if file_path.is_file():
                # 제외 패턴 확인
                if not any(file_path.match(pattern) 
                          for pattern in self.excluded_patterns):
                    files.append(file_path)
        
        return files
    
    def _calculate_checksum(self, plugin_path: Path) -> str:
        """체크섬 계산"""
        hasher = hashlib.sha256()
        
        for file_path in sorted(self._get_plugin_files(plugin_path)):
            hasher.update(file_path.read_bytes())
        
        return hasher.hexdigest()
    
    def _sign_package(self, package_path: Path):
        """패키지 서명"""
        # RSA 서명 구현
        pass
```

### 10.2 자동 업데이트 시스템

```python
# core/infrastructure/update_manager.py
import aiohttp
import asyncio
from typing import Dict, List, Optional
from packaging import version

class UpdateManager:
    """플러그인 업데이트 관리자"""
    
    def __init__(self, repository_url: str):
        self.repository_url = repository_url
        self.update_queue = asyncio.Queue()
        self.updating = {}
    
    async def check_updates(self, installed_plugins: Dict[str, str]) -> List[Dict]:
        """업데이트 확인"""
        updates = []
        
        async with aiohttp.ClientSession() as session:
            # 저장소에서 최신 버전 정보 가져오기
            async with session.get(f"{self.repository_url}/plugins.json") as resp:
                available_plugins = await resp.json()
            
            # 버전 비교
            for plugin_id, current_version in installed_plugins.items():
                if plugin_id in available_plugins:
                    latest_version = available_plugins[plugin_id]['version']
                    
                    if version.parse(latest_version) > version.parse(current_version):
                        updates.append({
                            'plugin_id': plugin_id,
                            'current_version': current_version,
                            'latest_version': latest_version,
                            'changelog': available_plugins[plugin_id].get('changelog', ''),
                            'download_url': available_plugins[plugin_id]['download_url']
                        })
        
        return updates
    
    async def update_plugin(self, plugin_id: str, download_url: str) -> bool:
        """플러그인 업데이트"""
        if plugin_id in self.updating:
            return False  # 이미 업데이트 중
        
        self.updating[plugin_id] = {
            'status': 'downloading',
            'progress': 0
        }
        
        try:
            # 플러그인 다운로드
            package_path = await self._download_plugin(plugin_id, download_url)
            
            # 검증
            if not await self._verify_package(package_path):
                raise ValueError("Package verification failed")
            
            # 기존 플러그인 백업
            backup_path = await self._backup_plugin(plugin_id)
            
            try:
                # 플러그인 설치
                await self._install_plugin(package_path, plugin_id)
                
                # 성공
                self.updating[plugin_id]['status'] = 'completed'
                return True
                
            except Exception as e:
                # 롤백
                await self._restore_plugin(plugin_id, backup_path)
                raise
                
        except Exception as e:
            self.updating[plugin_id]['status'] = 'failed'
            self.updating[plugin_id]['error'] = str(e)
            return False
            
        finally:
            # 정리
            del self.updating[plugin_id]
    
    async def _download_plugin(self, plugin_id: str, url: str) -> str:
        """플러그인 다운로드"""
        import tempfile
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                total_size = int(resp.headers.get('Content-Length', 0))
                
                # 임시 파일에 저장
                with tempfile.NamedTemporaryFile(delete=False, suffix='.plugin') as tmp:
                    downloaded = 0
                    
                    async for chunk in resp.content.iter_chunked(8192):
                        tmp.write(chunk)
                        downloaded += len(chunk)
                        
                        # 진행률 업데이트
                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            self.updating[plugin_id]['progress'] = progress
                    
                    return tmp.name
    
    async def _verify_package(self, package_path: str) -> bool:
        """패키지 검증"""
        # 체크섬 검증
        # 서명 검증
        return True
    
    async def _backup_plugin(self, plugin_id: str) -> str:
        """플러그인 백업"""
        import shutil
        backup_path = f"backups/{plugin_id}_{datetime.now().isoformat()}"
        shutil.copytree(f"plugins/{plugin_id}", backup_path)
        return backup_path
    
    async def _install_plugin(self, package_path: str, plugin_id: str):
        """플러그인 설치"""
        import zipfile
        
        # 기존 플러그인 제거
        plugin_dir = Path(f"plugins/{plugin_id}")
        if plugin_dir.exists():
            shutil.rmtree(plugin_dir)
        
        # 새 플러그인 압축 해제
        with zipfile.ZipFile(package_path, 'r') as zf:
            zf.extractall(plugin_dir)
    
    async def _restore_plugin(self, plugin_id: str, backup_path: str):
        """플러그인 복원"""
        import shutil
        
        plugin_dir = f"plugins/{plugin_id}"
        if Path(plugin_dir).exists():
            shutil.rmtree(plugin_dir)
        
        shutil.copytree(backup_path, plugin_dir)
```

---

## 📋 개발 체크리스트

### 플러그인 개발 체크리스트

- [ ] **1. 아키텍처 설계**
  - [ ] Clean Architecture 계층 분리
  - [ ] 도메인 모델 정의
  - [ ] 인터페이스 설계
  - [ ] 의존성 방향 확인

- [ ] **2. 매니페스트 작성**
  - [ ] 플러그인 메타데이터
  - [ ] API 버전 명시
  - [ ] 의존성 정의
  - [ ] 권한 요구사항

- [ ] **3. MVP 구현**
  - [ ] View 인터페이스 및 구현
  - [ ] Presenter 로직
  - [ ] Model/UseCase 구현
  - [ ] 이벤트 바인딩

- [ ] **4. 보안 구현**
  - [ ] 권한 검사
  - [ ] 입력 검증
  - [ ] 샌드박스 호환성
  - [ ] 리소스 제한 준수

- [ ] **5. 테스트**
  - [ ] 단위 테스트 (80% 커버리지)
  - [ ] 통합 테스트
  - [ ] 보안 테스트
  - [ ] 성능 테스트

- [ ] **6. 문서화**
  - [ ] API 문서
  - [ ] 사용자 가이드
  - [ ] 설정 스키마
  - [ ] 예제 코드

- [ ] **7. 배포 준비**
  - [ ] 패키지 빌드
  - [ ] 버전 태깅
  - [ ] 체인지로그
  - [ ] 업데이트 테스트

이 매뉴얼을 따라 Clean Architecture 원칙에 기반한 확장 가능하고 안전한 플러그인을 개발할 수 있습니다!