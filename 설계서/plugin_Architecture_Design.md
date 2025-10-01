Plugin System Design
목차

플러그인 아키텍처

1.1 플러그인 구조
1.2 라이프사이클 관리
1.3 의존성 해결 알고리즘


플러그인 인터페이스

2.1 IPlugin 인터페이스
2.2 Event System
2.3 Service Access


샌드박스 설계

3.1 프로세스 격리
3.2 리소스 제한
3.3 권한 시스템


플러그인 통신

4.1 IPC 메커니즘
4.2 메시지 프로토콜
4.3 데이터 직렬화




1. 플러그인 아키텍처
1.1 플러그인 구조
1.1.1 표준 디렉토리 구조
plugin_root/
├── manifest.yaml               # 플러그인 메타데이터 및 설정
├── plugin.py                  # 메인 진입점
├── requirements.txt           # Python 의존성
├── package.json              # Node.js 의존성 (옵션)
├── src/
│   ├── __init__.py
│   ├── core/                 # 핵심 비즈니스 로직
│   │   ├── models/          # 도메인 모델
│   │   ├── services/        # 도메인 서비스
│   │   └── interfaces/      # 추상 인터페이스
│   ├── application/         # 애플리케이션 계층
│   │   ├── commands/        # 명령 핸들러
│   │   ├── queries/         # 쿼리 핸들러
│   │   └── use_cases/       # 유스케이스
│   ├── presentation/        # 프레젠테이션 계층
│   │   ├── views/           # UI 컴포넌트
│   │   ├── presenters/      # MVP 프레젠터
│   │   └── widgets/         # 커스텀 위젯
│   └── infrastructure/      # 인프라 계층
│       ├── repositories/    # 데이터 접근
│       ├── external/        # 외부 서비스 통합
│       └── config/          # 설정 관리
├── resources/
│   ├── icons/              # 아이콘 리소스
│   ├── styles/             # 스타일시트 (CSS/QSS)
│   ├── templates/          # UI 템플릿
│   └── i18n/               # 다국어 파일
│       ├── en_US.json
│       ├── ko_KR.json
│       └── ja_JP.json
├── tests/
│   ├── unit/               # 단위 테스트
│   ├── integration/        # 통합 테스트
│   └── fixtures/           # 테스트 픽스처
├── docs/
│   ├── API.md              # API 문서
│   ├── USER_GUIDE.md       # 사용자 가이드
│   └── CHANGELOG.md        # 변경 이력
└── .plugin/                # 플러그인 런타임 데이터
    ├── cache/              # 캐시 데이터
    ├── logs/               # 로그 파일
    └── state/              # 상태 저장
1.1.2 매니페스트 스키마
yaml# manifest.yaml - 플러그인 메타데이터 정의
plugin:
  # 기본 정보
  id: "com.example.advanced_editor"      # 고유 식별자 (reverse domain notation)
  name: "Advanced Text Editor"           # 사용자 친화적 이름
  version: "2.1.0"                      # Semantic Versioning
  description: |
    A feature-rich text editor plugin with syntax highlighting,
    code completion, and advanced editing capabilities.
  
  # 개발자 정보
  author:
    name: "Example Corporation"
    email: "plugins@example.com"
    url: "https://example.com"
  
  # 라이선스 및 법적 정보
  license: "MIT"
  copyright: "© 2025 Example Corporation"
  
  # 플러그인 카테고리 및 태그
  category: "productivity"
  tags: ["editor", "code", "syntax-highlighting", "productivity"]

# API 호환성
api:
  minimum: "1.0.0"          # 최소 지원 API 버전
  maximum: "2.0.0"          # 최대 지원 API 버전
  target: "1.5.0"           # 권장 API 버전

# 의존성 정의
dependencies:
  required:
    - id: "com.example.syntax_highlighter"
      version: ">=1.5.0 <2.0.0"
      source: "official"    # official|community|local
    
    - id: "com.example.theme_engine"
      version: "^2.0.0"
      features: ["dark-mode", "custom-themes"]
  
  optional:
    - id: "com.example.spell_checker"
      version: "~1.2.0"
      reason: "Provides spell checking functionality"
  
  conflicts:
    - id: "com.competitor.editor"
      reason: "Provides conflicting editor functionality"

# 권한 요구사항
permissions:
  required:
    - filesystem.read:
        paths: ["~/Documents/**", "/tmp/**"]
        reason: "Read user documents and temporary files"
    
    - filesystem.write:
        paths: ["~/Documents/**", "/tmp/**"]
        reason: "Save edited documents"
    
    - network.http:
        domains: ["api.example.com", "cdn.example.com"]
        reason: "Sync settings and download resources"
  
  optional:
    - clipboard.read:
        reason: "Enhanced copy/paste functionality"
    
    - system.notifications:
        reason: "Show desktop notifications"

# 진입점 정의
entry_points:
  main: "src.main:AdvancedEditorPlugin"    # 메인 플러그인 클래스
  
  # 보조 진입점
  background:
    worker: "src.workers:BackgroundWorker"
    interval: 300                           # 실행 주기 (초)
  
  # 명령 핸들러
  commands:
    - id: "editor.new_file"
      handler: "src.commands:NewFileCommand"
      shortcut: "Ctrl+N"
    
    - id: "editor.save_file"
      handler: "src.commands:SaveFileCommand"
      shortcut: "Ctrl+S"

# UI 통합
ui:
  # 패널 정의
  panels:
    - id: "main_editor"
      type: "editor"
      title: "Editor"
      icon: "resources/icons/editor.svg"
      position: "center"
      singleton: true
      
    - id: "outline_view"
      type: "tool"
      title: "Outline"
      icon: "resources/icons/outline.svg"
      position: "right"
      default_size: [300, 600]
  
  # 메뉴 통합
  menu_items:
    - path: "File/New/Text File"
      command: "editor.new_file"
      icon: "resources/icons/new_file.svg"
      
    - path: "Edit/Advanced/Format Document"
      command: "editor.format"
      when: "editorHasSelection"
  
  # 툴바 통합
  toolbar_items:
    - id: "save_button"
      command: "editor.save_file"
      icon: "resources/icons/save.svg"
      tooltip: "Save current file"
      priority: 100

  # 컨텍스트 메뉴
  context_menus:
    - id: "editor_context"
      items:
        - command: "editor.cut"
          when: "editorHasSelection"
        - command: "editor.copy"
          when: "editorHasSelection"
        - command: "editor.paste"
        - separator: true
        - command: "editor.format_selection"

# 설정 스키마
settings:
  schema:
    editor.fontSize:
      type: "integer"
      default: 14
      minimum: 8
      maximum: 32
      description: "Editor font size in pixels"
    
    editor.theme:
      type: "string"
      default: "dark"
      enum: ["light", "dark", "high-contrast"]
      description: "Editor color theme"
    
    editor.autoSave:
      type: "object"
      properties:
        enabled:
          type: "boolean"
          default: true
        interval:
          type: "integer"
          default: 60
          minimum: 10
          description: "Auto-save interval in seconds"

# 기능 플래그
features:
  experimental:
    ai_completion: false
    collaborative_editing: false
  
  default_enabled:
    syntax_highlighting: true
    code_folding: true
    minimap: true

# 리소스 제한
resources:
  limits:
    memory: 512               # MB
    cpu_percent: 25          # 최대 CPU 사용률
    disk_space: 100          # MB
    file_handles: 50         # 최대 파일 핸들 수
1.1.3 플러그인 클래스 구조
pythonfrom typing import Dict, Any, Optional, List, Type
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
import asyncio
import logging

# 플러그인 기본 구조
class PluginBase(IPlugin):
    """모든 플러그인의 기본 클래스"""
    
    def __init__(self):
        self._context: Optional[PluginContext] = None
        self._state: PluginState = PluginState.UNINITIALIZED
        self._metadata: PluginMetadata = self._load_metadata()
        self._logger: Optional[logging.Logger] = None
        self._resources: ResourceManager = ResourceManager()
        self._event_handlers: Dict[str, List[EventHandler]] = {}
        self._service_registry: ServiceRegistry = ServiceRegistry()
        self._disposables: List[IDisposable] = []
    
    @property
    def id(self) -> str:
        """플러그인 ID"""
        return self._metadata.id
    
    @property
    def version(self) -> str:
        """플러그인 버전"""
        return self._metadata.version
    
    @property
    def state(self) -> PluginState:
        """현재 상태"""
        return self._state
    
    def initialize(self, context: PluginContext) -> None:
        """플러그인 초기화"""
        try:
            self._context = context
            self._logger = context.create_logger(self.id)
            self._state = PluginState.INITIALIZING
            
            # 리소스 초기화
            self._initialize_resources()
            
            # 서비스 등록
            self._register_services()
            
            # 이벤트 핸들러 등록
            self._register_event_handlers()
            
            # 커스텀 초기화
            self.on_initialize()
            
            self._state = PluginState.INITIALIZED
            self._logger.info(f"Plugin {self.id} initialized successfully")
            
        except Exception as e:
            self._state = PluginState.FAILED
            self._logger.error(f"Failed to initialize plugin: {e}")
            raise PluginInitializationError(f"Initialization failed: {e}")
    
    def activate(self) -> None:
        """플러그인 활성화"""
        if self._state != PluginState.INITIALIZED:
            raise InvalidStateError(f"Cannot activate from state {self._state}")
        
        try:
            self._state = PluginState.ACTIVATING
            
            # UI 컴포넌트 생성
            self._create_ui_components()
            
            # 백그라운드 작업 시작
            self._start_background_tasks()
            
            # 커스텀 활성화
            self.on_activate()
            
            self._state = PluginState.ACTIVE
            self._logger.info(f"Plugin {self.id} activated")
            
        except Exception as e:
            self._state = PluginState.FAILED
            self._logger.error(f"Failed to activate plugin: {e}")
            raise PluginActivationError(f"Activation failed: {e}")
    
    def deactivate(self) -> None:
        """플러그인 비활성화"""
        if self._state != PluginState.ACTIVE:
            return
        
        try:
            self._state = PluginState.DEACTIVATING
            
            # 백그라운드 작업 중지
            self._stop_background_tasks()
            
            # UI 컴포넌트 정리
            self._cleanup_ui_components()
            
            # 커스텀 비활성화
            self.on_deactivate()
            
            self._state = PluginState.DEACTIVATED
            self._logger.info(f"Plugin {self.id} deactivated")
            
        except Exception as e:
            self._logger.error(f"Error during deactivation: {e}")
            # 비활성화는 실패해도 계속 진행
            self._state = PluginState.DEACTIVATED
    
    def cleanup(self) -> None:
        """리소스 정리"""
        try:
            # 이벤트 핸들러 해제
            self._unregister_event_handlers()
            
            # 서비스 해제
            self._unregister_services()
            
            # Disposable 리소스 정리
            for disposable in reversed(self._disposables):
                try:
                    disposable.dispose()
                except Exception as e:
                    self._logger.error(f"Error disposing resource: {e}")
            
            # 리소스 매니저 정리
            self._resources.cleanup()
            
            # 커스텀 정리
            self.on_cleanup()
            
            self._state = PluginState.DISPOSED
            self._logger.info(f"Plugin {self.id} cleaned up")
            
        except Exception as e:
            self._logger.error(f"Error during cleanup: {e}")
    
    # 추상 메서드 - 서브클래스에서 구현
    @abstractmethod
    def on_initialize(self) -> None:
        """초기화 시 호출"""
        pass
    
    @abstractmethod
    def on_activate(self) -> None:
        """활성화 시 호출"""
        pass
    
    @abstractmethod
    def on_deactivate(self) -> None:
        """비활성화 시 호출"""
        pass
    
    @abstractmethod
    def on_cleanup(self) -> None:
        """정리 시 호출"""
        pass

# 고급 플러그인 구현 예제
class AdvancedEditorPlugin(PluginBase):
    """고급 텍스트 에디터 플러그인"""
    
    def __init__(self):
        super().__init__()
        self._editor_instances: Dict[str, EditorInstance] = {}
        self._syntax_manager: Optional[SyntaxManager] = None
        self._completion_engine: Optional[CompletionEngine] = None
        self._settings_manager: Optional[SettingsManager] = None
    
    def on_initialize(self) -> None:
        """플러그인 초기화"""
        # 설정 관리자 초기화
        self._settings_manager = SettingsManager(self._context)
        self._disposables.append(self._settings_manager)
        
        # 구문 강조 관리자 초기화
        self._syntax_manager = SyntaxManager()
        self._load_syntax_definitions()
        
        # 자동 완성 엔진 초기화
        self._completion_engine = CompletionEngine(
            context=self._context,
            syntax_manager=self._syntax_manager
        )
        
        # 명령 등록
        self._register_commands()
    
    def on_activate(self) -> None:
        """플러그인 활성화"""
        # 메인 에디터 패널 생성
        main_panel = self._create_editor_panel()
        self._context.panel_manager.add_panel(main_panel)
        
        # 아웃라인 뷰 생성
        outline_view = self._create_outline_view()
        self._context.panel_manager.add_panel(outline_view)
        
        # 파일 감시자 시작
        self._start_file_watcher()
    
    def on_deactivate(self) -> None:
        """플러그인 비활성화"""
        # 모든 에디터 인스턴스 저장
        for instance in self._editor_instances.values():
            if instance.is_dirty:
                self._auto_save(instance)
        
        # 파일 감시자 중지
        self._stop_file_watcher()
    
    def on_cleanup(self) -> None:
        """리소스 정리"""
        # 에디터 인스턴스 정리
        for instance in self._editor_instances.values():
            instance.dispose()
        self._editor_instances.clear()
        
        # 관리자 정리
        if self._syntax_manager:
            self._syntax_manager.cleanup()
        if self._completion_engine:
            self._completion_engine.cleanup()
1.2 라이프사이클 관리
1.2.1 상태 전이 모델
pythonclass PluginState(Enum):
    """플러그인 생명주기 상태"""
    
    # 초기 상태
    UNINITIALIZED = auto()      # 플러그인 객체 생성됨
    
    # 초기화 단계
    INITIALIZING = auto()       # 초기화 진행 중
    INITIALIZED = auto()        # 초기화 완료
    
    # 활성화 단계
    ACTIVATING = auto()         # 활성화 진행 중
    ACTIVE = auto()            # 정상 작동 중
    
    # 비활성화 단계
    DEACTIVATING = auto()      # 비활성화 진행 중
    DEACTIVATED = auto()       # 비활성화됨
    
    # 종료 단계
    DISPOSING = auto()         # 정리 진행 중
    DISPOSED = auto()          # 정리 완료
    
    # 오류 상태
    FAILED = auto()            # 오류 발생
    RECOVERING = auto()        # 복구 시도 중

# 상태 전이 규칙
VALID_TRANSITIONS = {
    PluginState.UNINITIALIZED: [PluginState.INITIALIZING],
    PluginState.INITIALIZING: [PluginState.INITIALIZED, PluginState.FAILED],
    PluginState.INITIALIZED: [PluginState.ACTIVATING, PluginState.DISPOSING],
    PluginState.ACTIVATING: [PluginState.ACTIVE, PluginState.FAILED],
    PluginState.ACTIVE: [PluginState.DEACTIVATING, PluginState.FAILED],
    PluginState.DEACTIVATING: [PluginState.DEACTIVATED, PluginState.FAILED],
    PluginState.DEACTIVATED: [PluginState.ACTIVATING, PluginState.DISPOSING],
    PluginState.DISPOSING: [PluginState.DISPOSED],
    PluginState.FAILED: [PluginState.RECOVERING, PluginState.DISPOSING],
    PluginState.RECOVERING: [PluginState.INITIALIZED, PluginState.FAILED],
    PluginState.DISPOSED: []  # 최종 상태
}

class LifecycleManager:
    """플러그인 생명주기 관리자"""
    
    def __init__(self, event_bus: IEventBus):
        self._plugins: Dict[str, PluginLifecycle] = {}
        self._event_bus = event_bus
        self._state_machine = StateMachine(VALID_TRANSITIONS)
        self._lifecycle_hooks: Dict[PluginState, List[LifecycleHook]] = defaultdict(list)
        self._recovery_strategies: Dict[str, RecoveryStrategy] = {}
    
    async def register_plugin(self, plugin: IPlugin) -> None:
        """플러그인 등록"""
        plugin_id = plugin.metadata.id
        
        if plugin_id in self._plugins:
            raise PluginAlreadyRegisteredError(f"Plugin {plugin_id} already registered")
        
        lifecycle = PluginLifecycle(
            plugin=plugin,
            state=PluginState.UNINITIALIZED,
            created_at=datetime.utcnow(),
            state_history=[]
        )
        
        self._plugins[plugin_id] = lifecycle
        
        # 생명주기 이벤트 발행
        await self._event_bus.publish(
            PluginRegisteredEvent(
                plugin_id=plugin_id,
                metadata=plugin.metadata
            )
        )
    
    async def transition_to(self, 
                          plugin_id: str, 
                          target_state: PluginState,
                          context: Optional[Dict[str, Any]] = None) -> None:
        """상태 전이 실행"""
        lifecycle = self._plugins.get(plugin_id)
        if not lifecycle:
            raise PluginNotFoundError(f"Plugin {plugin_id} not found")
        
        current_state = lifecycle.state
        
        # 상태 전이 유효성 검증
        if not self._state_machine.can_transition(current_state, target_state):
            raise InvalidStateTransitionError(
                f"Cannot transition from {current_state} to {target_state}"
            )
        
        try:
            # 전이 전 훅 실행
            await self._execute_hooks(plugin_id, f"before_{target_state.name.lower()}")
            
            # 상태 전이 로직 실행
            await self._execute_transition(lifecycle, target_state, context)
            
            # 상태 업데이트
            lifecycle.state = target_state
            lifecycle.state_history.append(
                StateTransition(
                    from_state=current_state,
                    to_state=target_state,
                    timestamp=datetime.utcnow(),
                    context=context
                )
            )
            
            # 전이 후 훅 실행
            await self._execute_hooks(plugin_id, f"after_{target_state.name.lower()}")
            
            # 상태 전이 이벤트 발행
            await self._event_bus.publish(
                PluginStateChangedEvent(
                    plugin_id=plugin_id,
                    old_state=current_state,
                    new_state=target_state,
                    context=context
                )
            )
            
        except Exception as e:
            # 오류 상태로 전이
            await self._handle_transition_error(lifecycle, e)
            raise
    
    async def _execute_transition(self,
                                lifecycle: PluginLifecycle,
                                target_state: PluginState,
                                context: Optional[Dict[str, Any]]) -> None:
        """상태별 전이 로직 실행"""
        plugin = lifecycle.plugin
        
        if target_state == PluginState.INITIALIZING:
            await self._initialize_plugin(plugin, context)
        elif target_state == PluginState.ACTIVATING:
            await self._activate_plugin(plugin, context)
        elif target_state == PluginState.DEACTIVATING:
            await self._deactivate_plugin(plugin, context)
        elif target_state == PluginState.DISPOSING:
            await self._dispose_plugin(plugin, context)
        elif target_state == PluginState.RECOVERING:
            await self._recover_plugin(plugin, context)
    
    async def _initialize_plugin(self, 
                               plugin: IPlugin, 
                               context: Optional[Dict[str, Any]]) -> None:
        """플러그인 초기화"""
        # 의존성 확인
        await self._verify_dependencies(plugin)
        
        # 권한 확인
        await self._verify_permissions(plugin)
        
        # 리소스 할당
        resources = await self._allocate_resources(plugin)
        
        # 플러그인 컨텍스트 생성
        plugin_context = self._create_plugin_context(plugin, resources)
        
        # 초기화 실행
        await asyncio.wait_for(
            plugin.initialize(plugin_context),
            timeout=30.0  # 30초 타임아웃
        )
    
    async def _handle_transition_error(self,
                                     lifecycle: PluginLifecycle,
                                     error: Exception) -> None:
        """전이 오류 처리"""
        plugin_id = lifecycle.plugin.metadata.id
        
        # 오류 로깅
        logger.error(f"State transition error for plugin {plugin_id}: {error}")
        
        # 오류 상태로 전이
        lifecycle.state = PluginState.FAILED
        lifecycle.last_error = error
        lifecycle.error_count += 1
        
        # 복구 전략 확인
        if plugin_id in self._recovery_strategies:
            strategy = self._recovery_strategies[plugin_id]
            if strategy.should_attempt_recovery(lifecycle):
                await self._schedule_recovery(lifecycle, strategy)
1.2.2 생명주기 이벤트 처리
python@dataclass
class LifecycleEvent:
    """생명주기 이벤트 기본 클래스"""
    plugin_id: str
    timestamp: datetime = field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = field(default_factory=dict)

# 생명주기 이벤트 타입
class PluginLoadingEvent(LifecycleEvent):
    """플러그인 로딩 시작"""
    source_path: str

class PluginLoadedEvent(LifecycleEvent):
    """플러그인 로딩 완료"""
    load_time_ms: int

class PluginInitializingEvent(LifecycleEvent):
    """플러그인 초기화 시작"""
    required_permissions: List[str]

class PluginInitializedEvent(LifecycleEvent):
    """플러그인 초기화 완료"""
    allocated_resources: Dict[str, Any]

class PluginActivatingEvent(LifecycleEvent):
    """플러그인 활성화 시작"""
    activation_context: Dict[str, Any]

class PluginActivatedEvent(LifecycleEvent):
    """플러그인 활성화 완료"""
    provided_services: List[str]

class PluginDeactivatingEvent(LifecycleEvent):
    """플러그인 비활성화 시작"""
    reason: str

class PluginDeactivatedEvent(LifecycleEvent):
    """플러그인 비활성화 완료"""
    cleanup_summary: Dict[str, Any]

class PluginFailedEvent(LifecycleEvent):
    """플러그인 오류 발생"""
    error_type: str
    error_message: str
    stack_trace: str
    recoverable: bool

class PluginRecoveringEvent(LifecycleEvent):
    """플러그인 복구 시작"""
    recovery_attempt: int
    recovery_strategy: str

class PluginRecoveredEvent(LifecycleEvent):
    """플러그인 복구 완료"""
    recovery_time_ms: int

# 생명주기 이벤트 핸들러
class LifecycleEventHandler:
    """생명주기 이벤트 처리기"""
    
    def __init__(self,
                 plugin_registry: IPluginRegistry,
                 notification_service: INotificationService,
                 monitoring_service: IMonitoringService):
        self._registry = plugin_registry
        self._notifications = notification_service
        self._monitoring = monitoring_service
        self._event_log: List[LifecycleEvent] = []
    
    async def handle_plugin_loaded(self, event: PluginLoadedEvent) -> None:
        """플러그인 로드 완료 처리"""
        # 레지스트리 업데이트
        await self._registry.update_status(
            event.plugin_id,
            PluginStatus.LOADED
        )
        
        # 성능 메트릭 기록
        await self._monitoring.record_metric(
            "plugin.load_time",
            event.load_time_ms,
            tags={"plugin_id": event.plugin_id}
        )
        
        # 알림 전송
        await self._notifications.notify(
            level=NotificationLevel.INFO,
            message=f"Plugin {event.plugin_id} loaded successfully",
            details={"load_time_ms": event.load_time_ms}
        )
    
    async def handle_plugin_failed(self, event: PluginFailedEvent) -> None:
        """플러그인 오류 처리"""
        # 오류 로깅
        logger.error(
            f"Plugin {event.plugin_id} failed: {event.error_message}",
            extra={
                "plugin_id": event.plugin_id,
                "error_type": event.error_type,
                "stack_trace": event.stack_trace
            }
        )
        
        # 레지스트리 업데이트
        await self._registry.update_status(
            event.plugin_id,
            PluginStatus.FAILED
        )
        
        # 모니터링 알림
        await self._monitoring.send_alert(
            AlertLevel.ERROR,
            f"Plugin failure: {event.plugin_id}",
            {
                "error": event.error_message,
                "recoverable": event.recoverable
            }
        )
        
        # 사용자 알림
        if not event.recoverable:
            await self._notifications.notify(
                level=NotificationLevel.ERROR,
                message=f"Plugin {event.plugin_id} has failed",
                details={
                    "error": event.error_message,
                    "action": "Please check plugin configuration"
                }
            )
1.2.3 복구 메커니즘
pythonclass RecoveryStrategy(ABC):
    """플러그인 복구 전략 기본 클래스"""
    
    @abstractmethod
    def should_attempt_recovery(self, lifecycle: PluginLifecycle) -> bool:
        """복구 시도 여부 결정"""
        pass
    
    @abstractmethod
    async def recover(self, plugin: IPlugin, context: RecoveryContext) -> bool:
        """복구 실행"""
        pass

class ExponentialBackoffRecovery(RecoveryStrategy):
    """지수 백오프 복구 전략"""
    
    def __init__(self,
                 initial_delay: float = 1.0,
                 max_delay: float = 60.0,
                 max_attempts: int = 5,
                 backoff_factor: float = 2.0):
        self._initial_delay = initial_delay
        self._max_delay = max_delay
        self._max_attempts = max_attempts
        self._backoff_factor = backoff_factor
    
    def should_attempt_recovery(self, lifecycle: PluginLifecycle) -> bool:
        """복구 시도 여부 결정"""
        # 최대 시도 횟수 확인
        if lifecycle.error_count >= self._max_attempts:
            return False
        
        # 복구 가능한 오류인지 확인
        if not self._is_recoverable_error(lifecycle.last_error):
            return False
        
        # 쿨다운 시간 확인
        if lifecycle.last_recovery_attempt:
            cooldown = self._calculate_cooldown(lifecycle.error_count)
            elapsed = (datetime.utcnow() - lifecycle.last_recovery_attempt).total_seconds()
            if elapsed < cooldown:
                return False
        
        return True
    
    async def recover(self, plugin: IPlugin, context: RecoveryContext) -> bool:
        """복구 실행"""
        try:
            # 상태 정리
            await self._cleanup_failed_state(plugin)
            
            # 재초기화 시도
            await plugin.cleanup()
            await asyncio.sleep(0.1)  # 짧은 대기
            
            # 새 컨텍스트로 초기화
            recovery_context = self._create_recovery_context(context)
            await plugin.initialize(recovery_context)
            
            # 이전 상태로 복원
            if context.previous_state == PluginState.ACTIVE:
                await plugin.activate()
            
            return True
            
        except Exception as e:
            logger.error(f"Recovery failed for plugin {plugin.id}: {e}")
            return False
    
    def _calculate_cooldown(self, attempt_count: int) -> float:
        """쿨다운 시간 계산"""
        delay = self._initial_delay * (self._backoff_factor ** (attempt_count - 1))
        return min(delay, self._max_delay)

class CircuitBreakerRecovery(RecoveryStrategy):
    """서킷 브레이커 패턴 복구 전략"""
    
    def __init__(self,
                 failure_threshold: int = 5,
                 recovery_timeout: float = 60.0,
                 half_open_max_attempts: int = 3):
        self._failure_threshold = failure_threshold
        self._recovery_timeout = recovery_timeout
        self._half_open_max_attempts = half_open_max_attempts
        self._circuit_states: Dict[str, CircuitState] = {}
    
    def should_attempt_recovery(self, lifecycle: PluginLifecycle) -> bool:
        """복구 시도 여부 결정"""
        plugin_id = lifecycle.plugin.metadata.id
        state = self._get_circuit_state(plugin_id)
        
        if state.status == CircuitStatus.OPEN:
            # 타임아웃 확인
            if state.is_timeout_expired(self._recovery_timeout):
                state.status = CircuitStatus.HALF_OPEN
                state.half_open_attempts = 0
                return True
            return False
        
        elif state.status == CircuitStatus.HALF_OPEN:
            # Half-open 상태에서 제한된 시도
            return state.half_open_attempts < self._half_open_max_attempts
        
        return True  # CLOSED 상태
    
    async def recover(self, plugin: IPlugin, context: RecoveryContext) -> bool:
        """복구 실행"""
        plugin_id = plugin.metadata.id
        state = self._get_circuit_state(plugin_id)
        
        try:
            # 복구 시도
            success = await self._attempt_recovery(plugin, context)
            
            if success:
                # 성공: 서킷 닫기
                state.status = CircuitStatus.CLOSED
                state.consecutive_failures = 0
                return True
            else:
                # 실패 처리
                return self._handle_recovery_failure(state)
                
        except Exception as e:
            logger.error(f"Circuit breaker recovery error: {e}")
            return self._handle_recovery_failure(state)

# 복구 조정자
class RecoveryCoordinator:
    """플러그인 복구 조정"""
    
    def __init__(self,
                 lifecycle_manager: LifecycleManager,
                 monitoring_service: IMonitoringService):
        self._lifecycle_manager = lifecycle_manager
        self._monitoring = monitoring_service
        self._recovery_queue: asyncio.Queue[RecoveryTask] = asyncio.Queue()
        self._recovery_tasks: Dict[str, asyncio.Task] = {}
        self._recovery_history: Dict[str, List[RecoveryAttempt]] = defaultdict(list)
    
    async def schedule_recovery(self,
                              plugin_id: str,
                              strategy: RecoveryStrategy,
                              delay: float = 0.0) -> None:
        """복구 스케줄링"""
        task = RecoveryTask(
            plugin_id=plugin_id,
            strategy=strategy,
            scheduled_at=datetime.utcnow(),
            delay=delay
        )
        
        await self._recovery_queue.put(task)
        
        # 복구 워커가 실행 중이 아니면 시작
        if "recovery_worker" not in self._recovery_tasks:
            self._recovery_tasks["recovery_worker"] = asyncio.create_task(
                self._recovery_worker()
            )
    
    async def _recovery_worker(self) -> None:
        """복구 작업 처리"""
        while True:
            try:
                task = await self._recovery_queue.get()
                
                # 지연 실행
                if task.delay > 0:
                    await asyncio.sleep(task.delay)
                
                # 복구 실행
                await self._execute_recovery(task)
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Recovery worker error: {e}")
1.3 의존성 해결 알고리즘
1.3.1 의존성 그래프 구축
pythonfrom typing import Set, Dict, List, Optional, Tuple
from collections import defaultdict, deque
import networkx as nx

@dataclass
class Dependency:
    """플러그인 의존성"""
    plugin_id: str
    version_constraint: VersionConstraint
    optional: bool = False
    features: List[str] = field(default_factory=list)

@dataclass
class DependencyNode:
    """의존성 그래프 노드"""
    plugin_id: str
    version: PluginVersion
    dependencies: List[Dependency]
    dependents: Set[str] = field(default_factory=set)
    
class DependencyGraph:
    """플러그인 의존성 그래프"""
    
    def __init__(self):
        self._graph = nx.DiGraph()
        self._plugin_versions: Dict[str, List[PluginVersion]] = defaultdict(list)
        self._constraints: Dict[Tuple[str, str], VersionConstraint] = {}
        
    def add_plugin(self, 
                  plugin_id: str, 
                  version: PluginVersion,
                  dependencies: List[Dependency]) -> None:
        """플러그인 추가"""
        node_id = f"{plugin_id}@{version}"
        
        # 노드 추가
        self._graph.add_node(node_id, 
                           plugin_id=plugin_id,
                           version=version,
                           dependencies=dependencies)
        
        # 버전 목록 업데이트
        self._plugin_versions[plugin_id].append(version)
        
        # 의존성 엣지 추가
        for dep in dependencies:
            if not dep.optional:
                # 제약 조건 저장
                self._constraints[(plugin_id, dep.plugin_id)] = dep.version_constraint
                
                # 가능한 모든 버전에 대해 엣지 추가
                for target_version in self._find_compatible_versions(dep):
                    target_id = f"{dep.plugin_id}@{target_version}"
                    self._graph.add_edge(node_id, target_id,
                                       constraint=dep.version_constraint)
    
    def find_solution(self, 
                     required_plugins: List[str],
                     installed_plugins: Dict[str, PluginVersion]) -> Optional[Dict[str, PluginVersion]]:
        """의존성 해결"""
        solver = DependencySolver(self)
        return solver.solve(required_plugins, installed_plugins)
    
    def detect_cycles(self) -> List[List[str]]:
        """순환 의존성 탐지"""
        try:
            cycles = list(nx.simple_cycles(self._graph))
            return cycles
        except nx.NetworkXNoCycle:
            return []
    
    def get_install_order(self, solution: Dict[str, PluginVersion]) -> List[str]:
        """설치 순서 계산"""
        # 솔루션에 해당하는 서브그래프 생성
        subgraph_nodes = [f"{pid}@{ver}" for pid, ver in solution.items()]
        subgraph = self._graph.subgraph(subgraph_nodes)
        
        # 위상 정렬
        try:
            return list(nx.topological_sort(subgraph))
        except nx.NetworkXUnfeasible:
            raise DependencyCycleError("Cannot determine install order due to cycles")

class DependencySolver:
    """의존성 해결 알고리즘"""
    
    def __init__(self, graph: DependencyGraph):
        self._graph = graph
        self._solution: Dict[str, PluginVersion] = {}
        self._conflicts: List[DependencyConflict] = []
        
    def solve(self,
             required_plugins: List[str],
             installed_plugins: Dict[str, PluginVersion]) -> Optional[Dict[str, PluginVersion]]:
        """의존성 해결 실행"""
        # 초기 상태 설정
        self._solution = installed_plugins.copy()
        
        # 백트래킹을 이용한 해결
        if self._solve_recursive(required_plugins, 0):
            return self._solution
        
        # 해결 실패
        return None
    
    def _solve_recursive(self, 
                        required: List[str], 
                        index: int) -> bool:
        """재귀적 의존성 해결"""
        if index >= len(required):
            # 모든 요구사항 처리 완료
            return self._validate_solution()
        
        plugin_id = required[index]
        
        # 이미 해결된 경우
        if plugin_id in self._solution:
            return self._solve_recursive(required, index + 1)
        
        # 가능한 버전 시도
        candidates = self._get_candidate_versions(plugin_id)
        
        for version in candidates:
            # 버전 선택
            self._solution[plugin_id] = version
            
            # 의존성 추가
            node_id = f"{plugin_id}@{version}"
            node_data = self._graph._graph.nodes[node_id]
            new_deps = [dep.plugin_id for dep in node_data['dependencies'] 
                       if not dep.optional]
            
            # 재귀 호출
            extended_required = required + new_deps
            if self._solve_recursive(extended_required, index + 1):
                return True
            
            # 백트래킹
            del self._solution[plugin_id]
        
        return False
    
    def _get_candidate_versions(self, plugin_id: str) -> List[PluginVersion]:
        """후보 버전 목록 생성"""
        all_versions = self._graph._plugin_versions.get(plugin_id, [])
        
        # 제약 조건 확인
        constraints = []
        for other_id, selected_version in self._solution.items():
            constraint_key = (other_id, plugin_id)
            if constraint_key in self._graph._constraints:
                constraints.append(self._graph._constraints[constraint_key])
        
        # 모든 제약을 만족하는 버전 필터링
        candidates = []
        for version in all_versions:
            if all(constraint.is_satisfied_by(version) for constraint in constraints):
                candidates.append(version)
        
        # 최신 버전 우선 정렬
        return sorted(candidates, reverse=True)
    
    def _validate_solution(self) -> bool:
        """솔루션 유효성 검증"""
        # 모든 의존성이 해결되었는지 확인
        for plugin_id, version in self._solution.items():
            node_id = f"{plugin_id}@{version}"
            if node_id not in self._graph._graph:
                continue
                
            node_data = self._graph._graph.nodes[node_id]
            for dep in node_data['dependencies']:
                if not dep.optional and dep.plugin_id not in self._solution:
                    return False
                
                if dep.plugin_id in self._solution:
                    dep_version = self._solution[dep.plugin_id]
                    if not dep.version_constraint.is_satisfied_by(dep_version):
                        return False
        
        return True

# 버전 제약 조건
class VersionConstraint:
    """버전 제약 조건"""
    
    def __init__(self, constraint_str: str):
        self._constraints = self._parse_constraint(constraint_str)
    
    def is_satisfied_by(self, version: PluginVersion) -> bool:
        """버전이 제약 조건을 만족하는지 확인"""
        for op, constraint_version in self._constraints:
            if not self._check_constraint(version, op, constraint_version):
                return False
        return True
    
    def _parse_constraint(self, constraint_str: str) -> List[Tuple[str, PluginVersion]]:
        """제약 조건 파싱"""
        # 예: ">=1.0.0 <2.0.0", "^1.5.0", "~1.2.0"
        constraints = []
        
        # Caret 범위 (^)
        if constraint_str.startswith("^"):
            base_version = PluginVersion.parse(constraint_str[1:])
            constraints.append((">=", base_version))
            constraints.append(("<", PluginVersion(base_version.major + 1, 0, 0)))
        
        # Tilde 범위 (~)
        elif constraint_str.startswith("~"):
            base_version = PluginVersion.parse(constraint_str[1:])
            constraints.append((">=", base_version))
            constraints.append(("<", PluginVersion(
                base_version.major, 
                base_version.minor + 1, 
                0
            )))
        
        # 복합 제약 조건
        else:
            parts = constraint_str.split()
            for part in parts:
                for op in [">=", "<=", ">", "<", "="]:
                    if part.startswith(op):
                        version_str = part[len(op):]
                        version = PluginVersion.parse(version_str)
                        constraints.append((op, version))
                        break
        
        return constraints
    
    def _check_constraint(self, 
                         version: PluginVersion, 
                         op: str, 
                         constraint: PluginVersion) -> bool:
        """개별 제약 조건 확인"""
        if op == "=":
            return version == constraint
        elif op == ">":
            return version > constraint
        elif op == ">=":
            return version >= constraint
        elif op == "<":
            return version < constraint
        elif op == "<=":
            return version <= constraint
        else:
            raise ValueError(f"Unknown operator: {op}")
1.3.2 충돌 감지 및 해결
python@dataclass
class DependencyConflict:
    """의존성 충돌"""
    type: ConflictType
    plugin_a: str
    plugin_b: str
    details: Dict[str, Any]

class ConflictType(Enum):
    """충돌 유형"""
    VERSION_MISMATCH = auto()      # 버전 불일치
    MUTUAL_EXCLUSION = auto()      # 상호 배타적
    FEATURE_CONFLICT = auto()      # 기능 충돌
    RESOURCE_CONFLICT = auto()     # 리소스 충돌
    API_INCOMPATIBLE = auto()      # API 비호환

class ConflictDetector:
    """의존성 충돌 감지기"""
    
    def __init__(self, plugin_registry: IPluginRegistry):
        self._registry = plugin_registry
        self._conflict_rules: List[ConflictRule] = []
        self._load_conflict_rules()
    
    def detect_conflicts(self, 
                        solution: Dict[str, PluginVersion]) -> List[DependencyConflict]:
        """충돌 감지"""
        conflicts = []
        
        # 버전 충돌 확인
        conflicts.extend(self._check_version_conflicts(solution))
        
        # 상호 배타 충돌 확인
        conflicts.extend(self._check_exclusion_conflicts(solution))
        
        # 기능 충돌 확인
        conflicts.extend(self._check_feature_conflicts(solution))
        
        # 리소스 충돌 확인
        conflicts.extend(self._check_resource_conflicts(solution))
        
        return conflicts
    
    def _check_version_conflicts(self, 
                                solution: Dict[str, PluginVersion]) -> List[DependencyConflict]:
        """버전 충돌 확인"""
        conflicts = []
        
        # 각 플러그인의 의존성 확인
        for plugin_id, version in solution.items():
            plugin_info = self._registry.get_plugin_info(plugin_id, version)
            
            for dep in plugin_info.dependencies:
                if dep.plugin_id in solution:
                    actual_version = solution[dep.plugin_id]
                    
                    if not dep.version_constraint.is_satisfied_by(actual_version):
                        conflicts.append(DependencyConflict(
                            type=ConflictType.VERSION_MISMATCH,
                            plugin_a=plugin_id,
                            plugin_b=dep.plugin_id,
                            details={
                                "required": str(dep.version_constraint),
                                "actual": str(actual_version)
                            }
                        ))
        
        return conflicts

class ConflictResolver:
    """충돌 해결자"""
    
    def __init__(self, dependency_graph: DependencyGraph):
        self._graph = dependency_graph
        self._resolution_strategies: Dict[ConflictType, ResolutionStrategy] = {
            ConflictType.VERSION_MISMATCH: VersionMismatchStrategy(),
            ConflictType.MUTUAL_EXCLUSION: MutualExclusionStrategy(),
            ConflictType.FEATURE_CONFLICT: FeatureConflictStrategy(),
            ConflictType.RESOURCE_CONFLICT: ResourceConflictStrategy()
        }
    
    def resolve_conflicts(self,
                         conflicts: List[DependencyConflict],
                         preferences: ResolutionPreferences) -> ResolutionResult:
        """충돌 해결"""
        resolutions = []
        unresolvable = []
        
        for conflict in conflicts:
            strategy = self._resolution_strategies.get(conflict.type)
            
            if strategy:
                resolution = strategy.resolve(conflict, self._graph, preferences)
                
                if resolution.is_successful:
                    resolutions.append(resolution)
                else:
                    unresolvable.append(conflict)
            else:
                unresolvable.append(conflict)
        
        return ResolutionResult(
            resolutions=resolutions,
            unresolvable_conflicts=unresolvable,
            is_complete=len(unresolvable) == 0
        )

2. 플러그인 인터페이스
2.1 IPlugin 인터페이스
2.1.1 핵심 인터페이스 정의
pythonfrom abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List, Callable, TypeVar, Generic
import asyncio

T = TypeVar('T')

class IPlugin(ABC):
    """플러그인 기본 인터페이스"""
    
    @property
    @abstractmethod
    def metadata(self) -> PluginMetadata:
        """플러그인 메타데이터"""
        pass
    
    @abstractmethod
    async def initialize(self, context: IPluginContext) -> None:
        """
        플러그인 초기화
        
        Args:
            context: 플러그인 실행 컨텍스트
            
        Raises:
            PluginInitializationError: 초기화 실패
        """
        pass
    
    @abstractmethod
    async def activate(self) -> None:
        """
        플러그인 활성화
        
        Raises:
            PluginActivationError: 활성화 실패
        """
        pass
    
    @abstractmethod
    async def deactivate(self) -> None:
        """플러그인 비활성화"""
        pass
    
    @abstractmethod
    async def cleanup(self) -> None:
        """리소스 정리"""
        pass

class IPluginContext(ABC):
    """플러그인 실행 컨텍스트"""
    
    @property
    @abstractmethod
    def plugin_id(self) -> str:
        """플러그인 ID"""
        pass
    
    @property
    @abstractmethod
    def data_directory(self) -> Path:
        """플러그인 데이터 디렉토리"""
        pass
    
    @property
    @abstractmethod
    def temp_directory(self) -> Path:
        """임시 디렉토리"""
        pass
    
    @abstractmethod
    def get_service(self, service_type: Type[T]) -> T:
        """서비스 획득"""
        pass
    
    @abstractmethod
    def emit_event(self, event: Event) -> None:
        """이벤트 발행"""
        pass
    
    @abstractmethod
    def subscribe_event(self, 
                       event_type: Type[Event], 
                       handler: EventHandler) -> Subscription:
        """이벤트 구독"""
        pass
    
    @abstractmethod
    def check_permission(self, permission: str) -> bool:
        """권한 확인"""
        pass
    
    @abstractmethod
    def request_permission(self, permission: str) -> PermissionRequest:
        """권한 요청"""
        pass
    
    @abstractmethod
    def create_logger(self, name: str) -> ILogger:
        """로거 생성"""
        pass

# 확장 인터페이스
class IConfigurablePlugin(IPlugin):
    """설정 가능한 플러그인"""
    
    @abstractmethod
    def get_configuration_schema(self) -> ConfigurationSchema:
        """설정 스키마 반환"""
        pass
    
    @abstractmethod
    def validate_configuration(self, config: Dict[str, Any]) -> ValidationResult:
        """설정 유효성 검증"""
        pass
    
    @abstractmethod
    def apply_configuration(self, config: Dict[str, Any]) -> None:
        """설정 적용"""
        pass

class IUIPlugin(IPlugin):
    """UI를 제공하는 플러그인"""
    
    @abstractmethod
    def get_panels(self) -> List[PanelDescriptor]:
        """패널 목록 반환"""
        pass
    
    @abstractmethod
    def create_panel(self, panel_id: str) -> IPanel:
        """패널 생성"""
        pass
    
    @abstractmethod
    def get_menu_items(self) -> List[MenuItemDescriptor]:
        """메뉴 아이템 반환"""
        pass
    
    @abstractmethod
    def get_toolbar_items(self) -> List[ToolbarItemDescriptor]:
        """툴바 아이템 반환"""
        pass

class IBackgroundPlugin(IPlugin):
    """백그라운드 작업 플러그인"""
    
    @abstractmethod
    def get_background_tasks(self) -> List[BackgroundTaskDescriptor]:
        """백그라운드 작업 목록"""
        pass
    
    @abstractmethod
    async def execute_task(self, task_id: str) -> TaskResult:
        """작업 실행"""
        pass
    
    @abstractmethod
    def get_task_schedule(self, task_id: str) -> TaskSchedule:
        """작업 스케줄"""
        pass
2.1.2 플러그인 기능 믹스인
pythonclass EventEmitterMixin:
    """이벤트 발행 기능"""
    
    def __init__(self):
        self._event_handlers: Dict[Type[Event], List[EventHandler]] = defaultdict(list)
        self._event_bus: Optional[IEventBus] = None
    
    def set_event_bus(self, event_bus: IEventBus) -> None:
        """이벤트 버스 설정"""
        self._event_bus = event_bus
    
    def emit(self, event: Event) -> None:
        """이벤트 발행"""
        if self._event_bus:
            self._event_bus.publish(event)
        
        # 로컬 핸들러 실행
        handlers = self._event_handlers.get(type(event), [])
        for handler in handlers:
            try:
                handler(event)
            except Exception as e:
                logger.error(f"Error in event handler: {e}")
    
    def on(self, event_type: Type[Event], handler: EventHandler) -> None:
        """이벤트 핸들러 등록"""
        self._event_handlers[event_type].append(handler)
    
    def off(self, event_type: Type[Event], handler: EventHandler) -> None:
        """이벤트 핸들러 해제"""
        if handler in self._event_handlers[event_type]:
            self._event_handlers[event_type].remove(handler)

class ServiceConsumerMixin:
    """서비스 소비 기능"""
    
    def __init__(self):
        self._service_locator: Optional[IServiceLocator] = None
        self._cached_services: Dict[Type, Any] = {}
    
    def set_service_locator(self, locator: IServiceLocator) -> None:
        """서비스 로케이터 설정"""
        self._service_locator = locator
    
    def get_service(self, service_type: Type[T]) -> T:
        """서비스 획득"""
        if service_type in self._cached_services:
            return self._cached_services[service_type]
        
        if not self._service_locator:
            raise ServiceNotAvailableError(f"Service locator not set")
        
        service = self._service_locator.get(service_type)
        if not service:
            raise ServiceNotFoundError(f"Service {service_type} not found")
        
        self._cached_services[service_type] = service
        return service
    
    def require_service(self, service_type: Type[T]) -> T:
        """필수 서비스 획득"""
        service = self.get_service(service_type)
        if not service:
            raise RequiredServiceNotFoundError(
                f"Required service {service_type} not available"
            )
        return service

class StateManagementMixin:
    """상태 관리 기능"""
    
    def __init__(self):
        self._state_store: Optional[IStateStore] = None
        self._state_cache: Dict[str, Any] = {}
        self._state_dirty: Set[str] = set()
    
    def set_state_store(self, store: IStateStore) -> None:
        """상태 저장소 설정"""
        self._state_store = store
    
    async def load_state(self, key: str, default: Any = None) -> Any:
        """상태 로드"""
        if key in self._state_cache:
            return self._state_cache[key]
        
        if self._state_store:
            value = await self._state_store.get(key)
            if value is not None:
                self._state_cache[key] = value
                return value
        
        return default
    
    async def save_state(self, key: str, value: Any) -> None:
        """상태 저장"""
        self._state_cache[key] = value
        self._state_dirty.add(key)
        
        if self._state_store:
            await self._state_store.set(key, value)
            self._state_dirty.discard(key)
    
    async def flush_state(self) -> None:
        """변경된 상태 플러시"""
        if self._state_store:
            for key in self._state_dirty:
                value = self._state_cache.get(key)
                if value is not None:
                    await self._state_store.set(key, value)
            self._state_dirty.clear()
2.1.3 플러그인 데코레이터
pythondef plugin(
    id: str,
    name: str,
    version: str,
    **metadata
):
    """플러그인 클래스 데코레이터"""
    def decorator(cls):
        # 메타데이터 설정
        cls._plugin_metadata = PluginMetadata(
            id=id,
            name=name,
            version=version,
            **metadata
        )
        
        # 원래 __init__ 저장
        original_init = cls.__init__
        
        # 새 __init__ 정의
        def new_init(self, *args, **kwargs):
            # 믹스인 초기화
            if hasattr(cls, '__mixin_init__'):
                cls.__mixin_init__(self)
            
            # 원래 초기화
            original_init(self, *args, **kwargs)
        
        cls.__init__ = new_init
        
        # metadata 프로퍼티 추가
        if not hasattr(cls, 'metadata'):
            cls.metadata = property(lambda self: self._plugin_metadata)
        
        return cls
    
    return decorator

def command(id: str, description: str = "", shortcut: Optional[str] = None):
    """명령 핸들러 데코레이터"""
    def decorator(func):
        func._command_info = CommandInfo(
            id=id,
            description=description,
            shortcut=shortcut,
            handler=func
        )
        return func
    return decorator

def event_handler(event_type: Type[Event], priority: int = 0):
    """이벤트 핸들러 데코레이터"""
    def decorator(func):
        if not hasattr(func, '_event_handlers'):
            func._event_handlers = []
        
        func._event_handlers.append({
            'event_type': event_type,
            'priority': priority,
            'handler': func
        })
        
        return func
    return decorator

def permission_required(*permissions: str):
    """권한 요구 데코레이터"""
    def decorator(func):
        @wraps(func)
        async def wrapper(self, *args, **kwargs):
            # 권한 확인
            context = getattr(self, '_context', None)
            if context:
                for permission in permissions:
                    if not context.check_permission(permission):
                        raise PermissionDeniedError(
                            f"Permission '{permission}' required"
                        )
            
            # 원래 함수 실행
            return await func(self, *args, **kwargs)
        
        return wrapper
    return decorator

# 사용 예제
@plugin(
    id="com.example.sample",
    name="Sample Plugin",
    version="1.0.0",
    author="Example Corp",
    description="A sample plugin demonstrating decorators"
)
class SamplePlugin(PluginBase, EventEmitterMixin, ServiceConsumerMixin):
    
    def on_initialize(self) -> None:
        """초기화"""
        self._editor_service = self.get_service(IEditorService)
    
    @command("sample.hello", "Say hello", "Ctrl+H")
    async def hello_command(self) -> None:
        """Hello 명령"""
        self.emit(NotificationEvent("Hello from sample plugin!"))
    
    @event_handler(FileOpenedEvent, priority=10)
    async def on_file_opened(self, event: FileOpenedEvent) -> None:
        """파일 열림 이벤트 처리"""
        logger.info(f"File opened: {event.file_path}")
    
    @permission_required("filesystem.read", "filesystem.write")
    async def process_file(self, file_path: Path) -> None:
        """파일 처리 (권한 필요)"""
        # 파일 처리 로직
        pass
2.2 Event System
2.2.1 이벤트 아키텍처
pythonclass Event(ABC):
    """이벤트 기본 클래스"""
    
    def __init__(self):
        self._id = str(uuid.uuid4())
        self._timestamp = datetime.utcnow()
        self._source: Optional[str] = None
        self._metadata: Dict[str, Any] = {}
        self._propagation_stopped = False
    
    @property
    def id(self) -> str:
        return self._id
    
    @property
    def timestamp(self) -> datetime:
        return self._timestamp
    
    @property
    def source(self) -> Optional[str]:
        return self._source
    
    def set_source(self, source: str) -> None:
        self._source = source
    
    def stop_propagation(self) -> None:
        """이벤트 전파 중지"""
        self._propagation_stopped = True
    
    @property
    def is_propagation_stopped(self) -> bool:
        return self._propagation_stopped

# 이벤트 카테고리
class SystemEvent(Event):
    """시스템 이벤트"""
    pass

class PluginEvent(Event):
    """플러그인 이벤트"""
    def __init__(self, plugin_id: str):
        super().__init__()
        self.plugin_id = plugin_id

class UserEvent(Event):
    """사용자 이벤트"""
    def __init__(self, user_action: str):
        super().__init__()
        self.user_action = user_action

# 이벤트 버스 구현
class EventBus(IEventBus):
    """중앙 이벤트 버스"""
    
    def __init__(self):
        self._handlers: Dict[Type[Event], List[HandlerInfo]] = defaultdict(list)
        self._interceptors: List[IEventInterceptor] = []
        self._event_queue: asyncio.Queue[Event] = asyncio.Queue()
        self._processing = False
        self._metrics = EventMetrics()
    
    def subscribe(self,
                 event_type: Type[Event],
                 handler: EventHandler,
                 priority: int = 0,
                 filter: Optional[EventFilter] = None) -> Subscription:
        """이벤트 구독"""
        handler_info = HandlerInfo(
            id=str(uuid.uuid4()),
            event_type=event_type,
            handler=handler,
            priority=priority,
            filter=filter
        )
        
        # 우선순위 순으로 정렬하여 삽입
        handlers = self._handlers[event_type]
        insert_index = bisect.bisect_left(
            handlers, 
            handler_info, 
            key=lambda h: -h.priority  # 높은 우선순위가 먼저
        )
        handlers.insert(insert_index, handler_info)
        
        # 구독 객체 반환
        return Subscription(
            id=handler_info.id,
            event_bus=self,
            event_type=event_type
        )
    
    def unsubscribe(self, subscription: Subscription) -> None:
        """구독 해제"""
        handlers = self._handlers.get(subscription.event_type, [])
        self._handlers[subscription.event_type] = [
            h for h in handlers if h.id != subscription.id
        ]
    
    async def publish(self, event: Event) -> None:
        """이벤트 발행"""
        # 메트릭 기록
        self._metrics.event_published(type(event))
        
        # 인터셉터 처리
        for interceptor in self._interceptors:
            event = await interceptor.intercept(event)
            if event is None:
                return
        
        # 큐에 추가
        await self._event_queue.put(event)
        
        # 처리 시작
        if not self._processing:
            asyncio.create_task(self._process_events())
    
    async def _process_events(self) -> None:
        """이벤트 처리"""
        self._processing = True
        
        try:
            while not self._event_queue.empty():
                event = await self._event_queue.get()
                
                if event.is_propagation_stopped:
                    continue
                
                # 핸들러 실행
                await self._dispatch_event(event)
                
        finally:
            self._processing = False
    
    async def _dispatch_event(self, event: Event) -> None:
        """이벤트 디스패치"""
        # 정확한 타입 매칭
        handlers = self._handlers.get(type(event), [])
        
        # 상위 타입 매칭
        for event_type in type(event).__mro__:
            if event_type in self._handlers and event_type != type(event):
                handlers.extend(self._handlers[event_type])
        
        # 핸들러 실행
        for handler_info in handlers:
            if event.is_propagation_stopped:
                break
            
            # 필터 확인
            if handler_info.filter and not handler_info.filter(event):
                continue
            
            try:
                # 핸들러 실행
                if asyncio.iscoroutinefunction(handler_info.handler):
                    await handler_info.handler(event)
                else:
                    handler_info.handler(event)
                
                # 메트릭 기록
                self._metrics.handler_executed(handler_info.id)
                
            except Exception as e:
                logger.error(
                    f"Error in event handler {handler_info.id}: {e}",
                    exc_info=True
                )
                
                # 오류 이벤트 발행
                error_event = HandlerErrorEvent(
                    original_event=event,
                    handler_id=handler_info.id,
                    error=e
                )
                await self.publish(error_event)
2.2.2 이벤트 패턴
python# 이벤트 집계
class EventAggregator:
    """이벤트 집계기"""
    
    def __init__(self, event_bus: IEventBus):
        self._event_bus = event_bus
        self._aggregations: Dict[str, AggregationRule] = {}
        self._buffers: Dict[str, List[Event]] = defaultdict(list)
        self._timers: Dict[str, asyncio.Task] = {}
    
    def create_aggregation(self,
                         name: str,
                         event_types: List[Type[Event]],
                         window_size: float,
                         aggregator: Callable[[List[Event]], Optional[Event]]) -> None:
        """집계 규칙 생성"""
        rule = AggregationRule(
            name=name,
            event_types=event_types,
            window_size=window_size,
            aggregator=aggregator
        )
        
        self._aggregations[name] = rule
        
        # 이벤트 구독
        for event_type in event_types:
            self._event_bus.subscribe(
                event_type,
                lambda e: self._handle_event(name, e)
            )
    
    def _handle_event(self, aggregation_name: str, event: Event) -> None:
        """이벤트 처리"""
        self._buffers[aggregation_name].append(event)
        
        # 타이머 시작/재시작
        if aggregation_name in self._timers:
            self._timers[aggregation_name].cancel()
        
        rule = self._aggregations[aggregation_name]
        self._timers[aggregation_name] = asyncio.create_task(
            self._flush_buffer(aggregation_name, rule.window_size)
        )
    
    async def _flush_buffer(self, aggregation_name: str, delay: float) -> None:
        """버퍼 플러시"""
        await asyncio.sleep(delay)
        
        events = self._buffers[aggregation_name]
        if not events:
            return
        
        rule = self._aggregations[aggregation_name]
        aggregated_event = rule.aggregator(events)
        
        if aggregated_event:
            await self._event_bus.publish(aggregated_event)
        
        # 버퍼 초기화
        self._buffers[aggregation_name] = []

# 이벤트 체인
class EventChain:
    """이벤트 체인"""
    
    def __init__(self, event_bus: IEventBus):
        self._event_bus = event_bus
        self._chains: Dict[str, ChainDefinition] = {}
    
    def define_chain(self,
                    name: str,
                    steps: List[ChainStep]) -> None:
        """체인 정의"""
        self._chains[name] = ChainDefinition(name=name, steps=steps)
        
        # 첫 번째 스텝 구독
        if steps:
            first_step = steps[0]
            self._event_bus.subscribe(
                first_step.trigger_event,
                lambda e: self._execute_chain(name, e, 0)
            )
    
    async def _execute_chain(self,
                           chain_name: str,
                           event: Event,
                           step_index: int) -> None:
        """체인 실행"""
        chain = self._chains[chain_name]
        
        if step_index >= len(chain.steps):
            return
        
        step = chain.steps[step_index]
        
        try:
            # 스텝 실행
            result = await step.handler(event)
            
            # 다음 스텝으로
            if result and step_index + 1 < len(chain.steps):
                next_event = result if isinstance(result, Event) else event
                await self._execute_chain(chain_name, next_event, step_index + 1)
            
        except Exception as e:
            logger.error(f"Chain execution error at step {step_index}: {e}")
            
            # 오류 핸들러 실행
            if step.error_handler:
                await step.error_handler(event, e)

# 이벤트 스트림
class EventStream:
    """이벤트 스트림 처리"""
    
    def __init__(self, event_bus: IEventBus):
        self._event_bus = event_bus
        self._streams: Dict[str, Stream] = {}
    
    def create_stream(self,
                     name: str,
                     source_events: List[Type[Event]]) -> 'Stream':
        """스트림 생성"""
        stream = Stream(name, self._event_bus)
        self._streams[name] = stream
        
        # 소스 이벤트 구독
        for event_type in source_events:
            self._event_bus.subscribe(
                event_type,
                stream.add_event
            )
        
        return stream

class Stream:
    """이벤트 스트림"""
    
    def __init__(self, name: str, event_bus: IEventBus):
        self.name = name
        self._event_bus = event_bus
        self._operators: List[StreamOperator] = []
        self._subscribers: List[StreamSubscriber] = []
    
    def filter(self, predicate: Callable[[Event], bool]) -> 'Stream':
        """필터 연산자"""
        self._operators.append(FilterOperator(predicate))
        return self
    
    def map(self, mapper: Callable[[Event], Event]) -> 'Stream':
        """맵 연산자"""
        self._operators.append(MapOperator(mapper))
        return self
    
    def buffer(self, size: int, timeout: float) -> 'Stream':
        """버퍼 연산자"""
        self._operators.append(BufferOperator(size, timeout))
        return self
    
    def debounce(self, delay: float) -> 'Stream':
        """디바운스 연산자"""
        self._operators.append(DebounceOperator(delay))
        return self
    
    def subscribe(self, handler: Callable[[Event], None]) -> Subscription:
        """스트림 구독"""
        subscriber = StreamSubscriber(handler)
        self._subscribers.append(subscriber)
        
        return Subscription(
            id=subscriber.id,
            stream=self
        )
    
    async def add_event(self, event: Event) -> None:
        """이벤트 추가"""
        # 연산자 체인 실행
        result = event
        for operator in self._operators:
            result = await operator.process(result)
            if result is None:
                return
        
        # 구독자에게 전달
        for subscriber in self._subscribers:
            await subscriber.handle(result)
2.3 Service Access
2.3.1 서비스 로케이터 패턴
pythonclass IServiceLocator(ABC):
    """서비스 로케이터 인터페이스"""
    
    @abstractmethod
    def register(self,
                service_type: Type[T],
                factory: ServiceFactory[T],
                lifetime: ServiceLifetime = ServiceLifetime.SINGLETON) -> None:
        """서비스 등록"""
        pass
    
    @abstractmethod
    def get(self, service_type: Type[T]) -> Optional[T]:
        """서비스 획득"""
        pass
    
    @abstractmethod
    def get_required(self, service_type: Type[T]) -> T:
        """필수 서비스 획득"""
        pass
    
    @abstractmethod
    def create_scope(self) -> 'IServiceScope':
        """서비스 스코프 생성"""
        pass

class ServiceLocator(IServiceLocator):
    """서비스 로케이터 구현"""
    
    def __init__(self):
        self._registry: Dict[Type, ServiceDescriptor] = {}
        self._singletons: Dict[Type, Any] = {}
        self._factories: Dict[Type, ServiceFactory] = {}
    
    def register(self,
                service_type: Type[T],
                factory: ServiceFactory[T],
                lifetime: ServiceLifetime = ServiceLifetime.SINGLETON) -> None:
        """서비스 등록"""
        descriptor = ServiceDescriptor(
            service_type=service_type,
            factory=factory,
            lifetime=lifetime
        )
        
        self._registry[service_type] = descriptor
        
        # 팩토리 저장
        if callable(factory):
            self._factories[service_type] = factory
        elif hasattr(factory, 'create'):
            self._factories[service_type] = factory.create
        else:
            raise ValueError(f"Invalid factory for {service_type}")
    
    def get(self, service_type: Type[T]) -> Optional[T]:
        """서비스 획득"""
        descriptor = self._registry.get(service_type)
        if not descriptor:
            return None
        
        # Singleton
        if descriptor.lifetime == ServiceLifetime.SINGLETON:
            if service_type not in self._singletons:
                self._singletons[service_type] = self._create_instance(descriptor)
            return self._singletons[service_type]
        
        # Transient
        elif descriptor.lifetime == ServiceLifetime.TRANSIENT:
            return self._create_instance(descriptor)
        
        # Scoped (현재 스코프에서 처리)
        else:
            return self._get_scoped_instance(descriptor)
    
    def _create_instance(self, descriptor: ServiceDescriptor) -> Any:
        """인스턴스 생성"""
        factory = self._factories[descriptor.service_type]
        
        # 의존성 주입
        if hasattr(factory, '__annotations__'):
            # 함수 시그니처 분석
            sig = inspect.signature(factory)
            kwargs = {}
            
            for param_name, param in sig.parameters.items():
                if param.annotation != param.empty:
                    # 서비스 타입인 경우 주입
                    if param.annotation in self._registry:
                        kwargs[param_name] = self.get(param.annotation)
            
            return factory(**kwargs)
        else:
            return factory()

# 서비스 생명주기
class ServiceLifetime(Enum):
    """서비스 생명주기"""
    SINGLETON = auto()     # 애플리케이션 전체에서 하나
    SCOPED = auto()       # 스코프당 하나
    TRANSIENT = auto()    # 요청할 때마다 새로 생성

# 서비스 스코프
class ServiceScope(IServiceScope):
    """서비스 스코프"""
    
    def __init__(self, parent_locator: ServiceLocator):
        self._parent = parent_locator
        self._scoped_instances: Dict[Type, Any] = {}
    
    def get(self, service_type: Type[T]) -> Optional[T]:
        """스코프된 서비스 획득"""
        # 스코프 인스턴스 확인
        if service_type in self._scoped_instances:
            return self._scoped_instances[service_type]
        
        # 부모에서 디스크립터 확인
        descriptor = self._parent._registry.get(service_type)
        if not descriptor:
            return None
        
        # Scoped 서비스인 경우
        if descriptor.lifetime == ServiceLifetime.SCOPED:
            instance = self._parent._create_instance(descriptor)
            self._scoped_instances[service_type] = instance
            return instance
        
        # 그 외는 부모에서 처리
        return self._parent.get(service_type)
    
    def dispose(self) -> None:
        """스코프 정리"""
        for instance in self._scoped_instances.values():
            if hasattr(instance, 'dispose'):
                instance.dispose()
        self._scoped_instances.clear()
2.3.2 서비스 레지스트리
pythonclass ServiceRegistry:
    """서비스 레지스트리"""
    
    def __init__(self):
        self._services: Dict[str, ServiceInfo] = {}
        self._categories: Dict[str, Set[str]] = defaultdict(set)
        self._dependencies: Dict[str, Set[str]] = defaultdict(set)
    
    def register_service(self, service_info: ServiceInfo) -> None:
        """서비스 등록"""
        service_id = service_info.id
        
        # 중복 확인
        if service_id in self._services:
            raise ServiceAlreadyRegisteredError(
                f"Service {service_id} already registered"
            )
        
        # 서비스 저장
        self._services[service_id] = service_info
        
        # 카테고리 인덱싱
        self._categories[service_info.category].add(service_id)
        
        # 의존성 그래프 업데이트
        for dep in service_info.dependencies:
            self._dependencies[service_id].add(dep)
    
    def get_service(self, service_id: str) -> Optional[ServiceInfo]:
        """서비스 정보 조회"""
        return self._services.get(service_id)
    
    def get_services_by_category(self, category: str) -> List[ServiceInfo]:
        """카테고리별 서비스 조회"""
        service_ids = self._categories.get(category, set())
        return [self._services[sid] for sid in service_ids]
    
    def get_service_dependencies(self, service_id: str) -> List[str]:
        """서비스 의존성 조회"""
        return list(self._dependencies.get(service_id, set()))
    
    def get_startup_order(self) -> List[str]:
        """서비스 시작 순서 계산"""
        # 위상 정렬을 통한 의존성 순서 계산
        graph = nx.DiGraph()
        
        # 노드 추가
        for service_id in self._services:
            graph.add_node(service_id)
        
        # 엣지 추가 (의존성)
        for service_id, deps in self._dependencies.items():
            for dep in deps:
                if dep in self._services:
                    graph.add_edge(dep, service_id)
        
        # 위상 정렬
        try:
            return list(nx.topological_sort(graph))
        except nx.NetworkXUnfeasible:
            raise ServiceDependencyCycleError("Circular dependency detected")

# 서비스 정보
@dataclass
class ServiceInfo:
    """서비스 정보"""
    id: str
    name: str
    category: str
    version: str
    interface_type: Type
    implementation_type: Type
    dependencies: List[str]
    configuration: Dict[str, Any]
    metadata: Dict[str, Any] = field(default_factory=dict)
2.3.3 서비스 프록시
pythonclass ServiceProxy(Generic[T]):
    """서비스 프록시"""
    
    def __init__(self,
                 service_type: Type[T],
                 service_locator: IServiceLocator):
        self._service_type = service_type
        self._service_locator = service_locator
        self._instance: Optional[T] = None
        self._interceptors: List[IInterceptor] = []
    
    def add_interceptor(self, interceptor: IInterceptor) -> None:
        """인터셉터 추가"""
        self._interceptors.append(interceptor)
    
    def __getattr__(self, name: str) -> Any:
        """동적 메서드 프록시"""
        # 서비스 인스턴스 확인
        if self._instance is None:
            self._instance = self._service_locator.get_required(self._service_type)
        
        # 원본 메서드 획득
        original_method = getattr(self._instance, name)
        
        # 메서드가 아닌 경우 그대로 반환
        if not callable(original_method):
            return original_method
        
        # 인터셉터 적용
        @wraps(original_method)
        async def intercepted_method(*args, **kwargs):
            # 호출 컨텍스트 생성
            context = MethodCallContext(
                service_type=self._service_type,
                method_name=name,
                args=args,
                kwargs=kwargs
            )
            
            # 인터셉터 체인 실행
            for interceptor in self._interceptors:
                context = await interceptor.before_call(context)
            
            try:
                # 실제 메서드 호출
                result = await original_method(*context.args, **context.kwargs)
                context.result = result
                
                # 사후 인터셉터
                for interceptor in reversed(self._interceptors):
                    context = await interceptor.after_call(context)
                
                return context.result
                
            except Exception as e:
                context.exception = e
                
                # 예외 인터셉터
                for interceptor in reversed(self._interceptors):
                    context = await interceptor.on_error(context)
                
                if context.exception:
                    raise context.exception
                
                return context.result
        
        return intercepted_method

# 서비스 인터셉터
class LoggingInterceptor(IInterceptor):
    """로깅 인터셉터"""
    
    async def before_call(self, context: MethodCallContext) -> MethodCallContext:
        """호출 전 로깅"""
        logger.debug(
            f"Calling {context.service_type.__name__}.{context.method_name}"
        )
        context.metadata['start_time'] = time.time()
        return context
    
    async def after_call(self, context: MethodCallContext) -> MethodCallContext:
        """호출 후 로깅"""
        duration = time.time() - context.metadata.get('start_time', 0)
        logger.debug(
            f"Completed {context.service_type.__name__}.{context.method_name} "
            f"in {duration:.3f}s"
        )
        return context
    
    async def on_error(self, context: MethodCallContext) -> MethodCallContext:
        """오류 로깅"""
        logger.error(
            f"Error in {context.service_type.__name__}.{context.method_name}: "
            f"{context.exception}"
        )
        return context

class CachingInterceptor(IInterceptor):
    """캐싱 인터셉터"""
    
    def __init__(self, cache: ICache, ttl: int = 300):
        self._cache = cache
        self._ttl = ttl
    
    async def before_call(self, context: MethodCallContext) -> MethodCallContext:
        """캐시 확인"""
        # 캐시 키 생성
        cache_key = self._generate_cache_key(context)
        
        # 캐시 조회
        cached_result = await self._cache.get(cache_key)
        if cached_result is not None:
            context.result = cached_result
            context.skip_call = True
        
        return context
    
    async def after_call(self, context: MethodCallContext) -> MethodCallContext:
        """결과 캐싱"""
        if not context.skip_call and context.result is not None:
            cache_key = self._generate_cache_key(context)
            await self._cache.set(cache_key, context.result, ttl=self._ttl)
        
        return context

3. 샌드박스 설계
3.1 프로세스 격리
3.1.1 격리 모델
pythonclass IsolationModel(Enum):
    """격리 모델"""
    NONE = auto()           # 격리 없음 (개발용)
    THREAD = auto()         # 스레드 격리
    PROCESS = auto()        # 프로세스 격리
    CONTAINER = auto()      # 컨테이너 격리 (Docker)
    VM = auto()            # 가상 머신 격리

class SandboxConfiguration:
    """샌드박스 설정"""
    
    def __init__(self):
        self.isolation_model = IsolationModel.PROCESS
        self.resource_limits = ResourceLimits()
        self.security_policy = SecurityPolicy()
        self.ipc_config = IPCConfiguration()
        self.monitoring_config = MonitoringConfiguration()

class ProcessSandbox(ISandbox):
    """프로세스 기반 샌드박스"""
    
    def __init__(self, config: SandboxConfiguration):
        self._config = config
        self._process: Optional[multiprocessing.Process] = None
        self._ipc_channel: Optional[IPCChannel] = None
        self._monitor: Optional[ProcessMonitor] = None
        self._state = SandboxState.CREATED
    
    async def start(self, plugin_path: Path) -> None:
        """샌드박스 시작"""
        if self._state != SandboxState.CREATED:
            raise InvalidStateError(f"Cannot start from state {self._state}")
        
        try:
            # IPC 채널 생성
            self._ipc_channel = self._create_ipc_channel()
            
            # 프로세스 생성
            self._process = multiprocessing.Process(
                target=self._sandbox_main,
                args=(plugin_path, self._ipc_channel, self._config)
            )
            
            # 리소스 제한 설정
            self._apply_resource_limits()
            
            # 보안 정책 적용
            self._apply_security_policy()
            
            # 프로세스 시작
            self._process.start()
            
            # 모니터 시작
            self._monitor = ProcessMonitor(self._process.pid)
            await self._monitor.start()
            
            self._state = SandboxState.RUNNING
            
        except Exception as e:
            self._state = SandboxState.FAILED
            raise SandboxStartError(f"Failed to start sandbox: {e}")
    
    def _sandbox_main(self,
                     plugin_path: Path,
                     ipc_channel: IPCChannel,
                     config: SandboxConfiguration) -> None:
        """샌드박스 프로세스 메인 함수"""
        try:
            # 샌드박스 환경 초기화
            sandbox_env = SandboxEnvironment(config)
            sandbox_env.initialize()
            
            # 플러그인 로더 생성
            loader = SandboxPluginLoader(sandbox_env)
            
            # 플러그인 로드
            plugin = loader.load_plugin(plugin_path)
            
            # IPC 핸들러 설정
            ipc_handler = SandboxIPCHandler(plugin, ipc_channel)
            ipc_handler.start()
            
            # 메인 루프
            while True:
                try:
                    message = ipc_channel.receive()
                    if message.type == MessageType.SHUTDOWN:
                        break
                    
                    response = ipc_handler.handle_message(message)
                    ipc_channel.send(response)
                    
                except Exception as e:
                    error_response = ErrorMessage(str(e))
                    ipc_channel.send(error_response)
            
        except Exception as e:
            logger.error(f"Sandbox process error: {e}")
        finally:
            # 정리
            if 'plugin' in locals():
                plugin.cleanup()
            sandbox_env.cleanup()
    
    def _apply_resource_limits(self) -> None:
        """리소스 제한 적용"""
        if not self._process:
            return
        
        limits = self._config.resource_limits
        
        # CPU 제한 (Linux cgroups)
        if platform.system() == "Linux":
            self._apply_cgroup_limits(limits)
        
        # 메모리 제한 (rlimit)
        if limits.memory_mb:
            import resource
            memory_bytes = limits.memory_mb * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (memory_bytes, memory_bytes))
        
        # 파일 핸들 제한
        if limits.max_file_handles:
            import resource
            resource.setrlimit(
                resource.RLIMIT_NOFILE, 
                (limits.max_file_handles, limits.max_file_handles)
            )
3.1.2 컨테이너 격리
pythonclass ContainerSandbox(ISandbox):
    """Docker 컨테이너 기반 샌드박스"""
    
    def __init__(self, config: SandboxConfiguration):
        self._config = config
        self._container: Optional[Container] = None
        self._docker_client: Optional[DockerClient] = None
        self._volumes: Dict[str, Dict[str, str]] = {}
    
    async def start(self, plugin_path: Path) -> None:
        """컨테이너 샌드박스 시작"""
        try:
            # Docker 클라이언트 생성
            self._docker_client = docker.from_env()
            
            # 이미지 확인/빌드
            image = await self._ensure_sandbox_image()
            
            # 볼륨 설정
            self._setup_volumes(plugin_path)
            
            # 컨테이너 생성 및 시작
            self._container = self._docker_client.containers.run(
                image=image,
                detach=True,
                volumes=self._volumes,
                environment=self._create_environment(),
                network_mode="bridge",
                mem_limit=f"{self._config.resource_limits.memory_mb}m",
                cpu_quota=self._config.resource_limits.cpu_percent * 1000,
                pids_limit=self._config.resource_limits.max_processes,
                security_opt=self._create_security_options(),
                cap_drop=["ALL"],
                cap_add=self._get_required_capabilities(),
                read_only=True,
                tmpfs={"/tmp": "size=100M,mode=1777"}
            )
            
            # 네트워크 설정
            await self._setup_network()
            
            # 상태 확인
            self._container.reload()
            if self._container.status != "running":
                raise SandboxStartError("Container failed to start")
            
        except Exception as e:
            if self._container:
                self._container.remove(force=True)
            raise SandboxStartError(f"Failed to start container: {e}")
    
    async def _ensure_sandbox_image(self) -> str:
        """샌드박스 이미지 확인/빌드"""
        image_name = "plugin-sandbox:latest"
        
        try:
            # 이미지 존재 확인
            self._docker_client.images.get(image_name)
        except docker.errors.ImageNotFound:
            # Dockerfile 생성
            dockerfile_content = self._generate_dockerfile()
            
            # 이미지 빌드
            with tempfile.TemporaryDirectory() as build_dir:
                dockerfile_path = Path(build_dir) / "Dockerfile"
                dockerfile_path.write_text(dockerfile_content)
                
                self._docker_client.images.build(
                    path=build_dir,
                    tag=image_name,
                    rm=True
                )
        
        return image_name
    
    def _generate_dockerfile(self) -> str:
        """Dockerfile 생성"""
        return """
FROM python:3.11-slim

# 보안 사용자 생성
RUN useradd -m -u 1000 -s /bin/bash sandbox

# 필수 패키지 설치
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    libseccomp2 \
    && rm -rf /var/lib/apt/lists/*

# 작업 디렉토리 설정
WORKDIR /sandbox

# 샌드박스 런타임 복사
COPY sandbox_runtime.py /sandbox/
COPY requirements.txt /sandbox/

# 의존성 설치
RUN pip install --no-cache-dir -r requirements.txt

# 권한 설정
RUN chown -R sandbox:sandbox /sandbox

# 사용자 전환
USER sandbox

# 진입점
ENTRYPOINT ["python", "/sandbox/sandbox_runtime.py"]
"""
    
    def _create_security_options(self) -> List[str]:
        """보안 옵션 생성"""
        return [
            "no-new-privileges",
            f"seccomp={self._generate_seccomp_profile()}",
            "apparmor=docker-default"
        ]
    
    def _generate_seccomp_profile(self) -> str:
        """Seccomp 프로파일 생성"""
        profile = {
            "defaultAction": "SCMP_ACT_ERRNO",
            "architectures": ["SCMP_ARCH_X86_64"],
            "syscalls": [
                {
                    "names": [
                        # 허용할 시스템 콜 목록
                        "read", "write", "open", "close",
                        "stat", "fstat", "lstat",
                        "mmap", "mprotect", "munmap",
                        "brk", "rt_sigaction", "rt_sigprocmask",
                        "access", "socket", "connect",
                        "sendto", "recvfrom", "shutdown",
                        "getsockname", "getpeername",
                        "setsockopt", "getsockopt",
                        "clone", "execve", "exit", "exit_group",
                        "wait4", "fcntl", "getcwd", "getdents64",
                        "ioctl", "pipe", "select", "poll",
                        # 추가 필요한 시스템 콜
                    ],
                    "action": "SCMP_ACT_ALLOW"
                }
            ]
        }
        
        # 프로파일을 임시 파일로 저장
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(profile, f)
            return f.name
3.1.3 격리 환경 관리
pythonclass SandboxEnvironment:
    """샌드박스 환경 관리"""
    
    def __init__(self, config: SandboxConfiguration):
        self._config = config
        self._original_env: Dict[str, str] = {}
        self._sandbox_fs: Optional[SandboxFilesystem] = None
        self._network_namespace: Optional[NetworkNamespace] = None
    
    def initialize(self) -> None:
        """샌드박스 환경 초기화"""
        # 환경 변수 격리
        self._isolate_environment()
        
        # 파일시스템 격리
        self._setup_filesystem()
        
        # 네트워크 격리
        if self._config.network_isolation:
            self._setup_network_isolation()
        
        # 시스템 호출 필터링
        self._setup_syscall_filter()
    
    def _isolate_environment(self) -> None:
        """환경 변수 격리"""
        # 원본 환경 저장
        self._original_env = os.environ.copy()
        
        # 환경 초기화
        os.environ.clear()
        
        # 필수 환경 변수만 설정
        safe_env = {
            'PATH': '/usr/local/bin:/usr/bin:/bin',
            'HOME': '/sandbox/home',
            'TEMP': '/sandbox/tmp',
            'TMP': '/sandbox/tmp',
            'PLUGIN_SANDBOX': '1',
            'PYTHONPATH': '/sandbox/lib'
        }
        
        os.environ.update(safe_env)
    
    def _setup_filesystem(self) -> None:
        """파일시스템 격리"""
        self._sandbox_fs = SandboxFilesystem(self._config.filesystem_config)
        
        # 가상 파일시스템 마운트
        self._sandbox_fs.mount_virtual_fs()
        
        # 읽기 전용 바인드 마운트
        for src, dst in self._config.readonly_mounts.items():
            self._sandbox_fs.bind_mount(src, dst, readonly=True)
        
        # 쓰기 가능 영역 설정
        for path in self._config.writable_paths:
            self._sandbox_fs.make_writable(path)
    
    def _setup_network_isolation(self) -> None:
        """네트워크 격리"""
        self._network_namespace = NetworkNamespace()
        
        # 네임스페이스 생성
        self._network_namespace.create()
        
        # 로컬호스트만 허용
        if self._config.network_policy == NetworkPolicy.LOCALHOST_ONLY:
            self._network_namespace.setup_localhost_only()
        
        # 특정 호스트만 허용
        elif self._config.network_policy == NetworkPolicy.WHITELIST:
            for host in self._config.allowed_hosts:
                self._network_namespace.allow_host(host)
    
    def _setup_syscall_filter(self) -> None:
        """시스템 호출 필터 설정"""
        if platform.system() != "Linux":
            return
        
        try:
            import seccomp
            
            # 필터 생성
            filter = seccomp.SyscallFilter(seccomp.KILL)
            
            # 허용할 시스템 호출 추가
            allowed_syscalls = [
                'read', 'write', 'open', 'close',
                'stat', 'fstat', 'lstat',
                'mmap', 'mprotect', 'munmap',
                'brk', 'access', 'getcwd',
                # 네트워크 관련 (조건부)
                'socket', 'connect', 'send', 'recv',
                # 프로세스 관련
                'getpid', 'getuid', 'getgid',
                # 시간 관련
                'clock_gettime', 'gettimeofday'
            ]
            
            for syscall in allowed_syscalls:
                filter.add_rule(seccomp.ALLOW, syscall)
            
            # 필터 적용
            filter.load()
            
        except ImportError:
            logger.warning("seccomp not available, syscall filtering disabled")

class SandboxFilesystem:
    """샌드박스 파일시스템"""
    
    def __init__(self, config: FilesystemConfig):
        self._config = config
        self._mounts: List[Mount] = []
        self._original_cwd = os.getcwd()
    
    def mount_virtual_fs(self) -> None:
        """가상 파일시스템 마운트"""
        # 임시 루트 생성
        sandbox_root = Path(tempfile.mkdtemp(prefix="sandbox_"))
        
        # 디렉토리 구조 생성
        (sandbox_root / "bin").mkdir()
        (sandbox_root / "lib").mkdir()
        (sandbox_root / "tmp").mkdir(mode=0o1777)
        (sandbox_root / "home").mkdir()
        
        # chroot 설정 (Linux)
        if platform.system() == "Linux" and os.geteuid() == 0:
            os.chroot(str(sandbox_root))
            os.chdir("/")
    
    def bind_mount(self, source: Path, target: Path, readonly: bool = True) -> None:
        """바인드 마운트"""
        if platform.system() != "Linux":
            # 다른 플랫폼에서는 심볼릭 링크로 대체
            target.symlink_to(source)
            return
        
        # 마운트 실행
        mount_flags = ["bind"]
        if readonly:
            mount_flags.append("ro")
        
        subprocess.run([
            "mount",
            "--bind",
            "-o", ",".join(mount_flags),
            str(source),
            str(target)
        ], check=True)
        
        self._mounts.append(Mount(source, target, readonly))
3.2 리소스 제한
3.2.1 CPU 및 메모리 제한
pythonclass ResourceLimits:
    """리소스 제한 설정"""
    
    def __init__(self):
        self.cpu_percent: int = 25              # CPU 사용률 (%)
        self.cpu_cores: Optional[List[int]] = None  # 특정 코어 제한
        self.memory_mb: int = 512               # 메모리 제한 (MB)
        self.memory_swap_mb: int = 0            # 스왑 제한 (MB)
        self.disk_io_read_bps: Optional[int] = None   # 읽기 속도 제한
        self.disk_io_write_bps: Optional[int] = None  # 쓰기 속도 제한
        self.network_bandwidth_bps: Optional[int] = None  # 네트워크 대역폭
        self.max_processes: int = 10            # 최대 프로세스 수
        self.max_threads: int = 50              # 최대 스레드 수
        self.max_file_handles: int = 100        # 최대 파일 핸들
        self.max_file_size_mb: int = 100        # 최대 파일 크기

class ResourceController:
    """리소스 제어기"""
    
    def __init__(self, limits: ResourceLimits):
        self._limits = limits
        self._cgroup_manager: Optional[CGroupManager] = None
        self._resource_monitor: Optional[ResourceMonitor] = None
    
    def apply_limits(self, process_id: int) -> None:
        """리소스 제한 적용"""
        # 플랫폼별 처리
        if platform.system() == "Linux":
            self._apply_linux_limits(process_id)
        elif platform.system() == "Windows":
            self._apply_windows_limits(process_id)
        elif platform.system() == "Darwin":
            self._apply_macos_limits(process_id)
    
    def _apply_linux_limits(self, pid: int) -> None:
        """Linux 리소스 제한"""
        # Cgroup v2 사용
        if self._is_cgroup_v2_available():
            self._cgroup_manager = CGroupV2Manager()
            
            # CPU 제한
            if self._limits.cpu_percent:
                cpu_quota = self._limits.cpu_percent * 1000  # 마이크로초
                self._cgroup_manager.set_cpu_quota(pid, cpu_quota, 100000)
            
            if self._limits.cpu_cores:
                self._cgroup_manager.set_cpu_affinity(pid, self._limits.cpu_cores)
            
            # 메모리 제한
            if self._limits.memory_mb:
                memory_bytes = self._limits.memory_mb * 1024 * 1024
                self._cgroup_manager.set_memory_limit(pid, memory_bytes)
            
            # I/O 제한
            if self._limits.disk_io_read_bps:
                self._cgroup_manager.set_io_limit(
                    pid, 
                    read_bps=self._limits.disk_io_read_bps
                )
        
        # rlimit 사용 (폴백)
        else:
            self._apply_rlimits(pid)
    
    def _apply_rlimits(self, pid: int) -> None:
        """rlimit을 사용한 리소스 제한"""
        import resource
        
        # 프로세스에 대해 prlimit 사용
        if hasattr(resource, 'prlimit'):
            # 메모리 제한
            if self._limits.memory_mb:
                memory_bytes = self._limits.memory_mb * 1024 * 1024
                resource.prlimit(pid, resource.RLIMIT_AS, (memory_bytes, memory_bytes))
            
            # 프로세스 수 제한
            if self._limits.max_processes:
                resource.prlimit(
                    pid, 
                    resource.RLIMIT_NPROC, 
                    (self._limits.max_processes, self._limits.max_processes)
                )
            
            # 파일 핸들 제한
            if self._limits.max_file_handles:
                resource.prlimit(
                    pid,
                    resource.RLIMIT_NOFILE,
                    (self._limits.max_file_handles, self._limits.max_file_handles)
                )

class CGroupV2Manager:
    """Cgroup v2 관리자"""
    
    def __init__(self):
        self._cgroup_root = Path("/sys/fs/cgroup")
        self._sandbox_group = self._cgroup_root / "sandbox"
        self._ensure_cgroup_exists()
    
    def _ensure_cgroup_exists(self) -> None:
        """Cgroup 존재 확인 및 생성"""
        if not self._sandbox_group.exists():
            self._sandbox_group.mkdir(parents=True)
            
            # 컨트롤러 활성화
            controllers = ["cpu", "memory", "io", "pids"]
            subtree_control = self._sandbox_group.parent / "cgroup.subtree_control"
            
            for controller in controllers:
                subtree_control.write_text(f"+{controller}\n")
    
    def create_sandbox_group(self, sandbox_id: str) -> Path:
        """샌드박스용 cgroup 생성"""
        group_path = self._sandbox_group / sandbox_id
        group_path.mkdir(exist_ok=True)
        return group_path
    
    def set_cpu_quota(self, pid: int, quota_us: int, period_us: int) -> None:
        """CPU 쿼터 설정"""
        group_path = self._get_process_cgroup(pid)
        
        # CPU 최대 사용량 설정
        cpu_max = group_path / "cpu.max"
        cpu_max.write_text(f"{quota_us} {period_us}\n")
    
    def set_memory_limit(self, pid: int, limit_bytes: int) -> None:
        """메모리 제한 설정"""
        group_path = self._get_process_cgroup(pid)
        
        # 메모리 제한
        memory_max = group_path / "memory.max"
        memory_max.write_text(f"{limit_bytes}\n")
        
        # 스왑 비활성화
        memory_swap = group_path / "memory.swap.max"
        memory_swap.write_text("0\n")
3.2.2 I/O 및 네트워크 제한
pythonclass IOController:
    """I/O 제어기"""
    
    def __init__(self, limits: ResourceLimits):
        self._limits = limits
        self._io_monitor = IOMonitor()
    
    def apply_io_limits(self, pid: int) -> None:
        """I/O 제한 적용"""
        if platform.system() == "Linux":
            self._apply_linux_io_limits(pid)
    
    def _apply_linux_io_limits(self, pid: int) -> None:
        """Linux I/O 제한"""
        # 블록 디바이스 찾기
        root_device = self._find_root_device()
        
        if not root_device:
            logger.warning("Cannot find root device for I/O limits")
            return
        
        # Cgroup I/O 제한
        cgroup_path = self._get_process_cgroup(pid)
        io_max = cgroup_path / "io.max"
        
        limits = []
        if self._limits.disk_io_read_bps:
            limits.append(f"{root_device} rbps={self._limits.disk_io_read_bps}")
        
        if self._limits.disk_io_write_bps:
            limits.append(f"{root_device} wbps={self._limits.disk_io_write_bps}")
        
        if limits:
            io_max.write_text("\n".join(limits) + "\n")
    
    def _find_root_device(self) -> Optional[str]:
        """루트 디바이스 찾기"""
        try:
            # /proc/mounts에서 루트 파일시스템 찾기
            with open("/proc/mounts", "r") as f:
                for line in f:
                    parts = line.split()
                    if len(parts) >= 2 and parts[1] == "/":
                        device = parts[0]
                        # 디바이스 번호 찾기
                        stat = os.stat(device)
                        major = os.major(stat.st_rdev)
                        minor = os.minor(stat.st_rdev)
                        return f"{major}:{minor}"
        except Exception as e:
            logger.error(f"Error finding root device: {e}")
        
        return None

class NetworkController:
    """네트워크 제어기"""
    
    def __init__(self, limits: ResourceLimits):
        self._limits = limits
        self._tc_manager = TrafficControlManager()
    
    def apply_network_limits(self, namespace: str) -> None:
        """네트워크 제한 적용"""
        if not self._limits.network_bandwidth_bps:
            return
        
        # Traffic Control을 사용한 대역폭 제한
        self._tc_manager.set_bandwidth_limit(
            namespace=namespace,
            bandwidth_bps=self._limits.network_bandwidth_bps
        )

class TrafficControlManager:
    """Traffic Control 관리자"""
    
    def set_bandwidth_limit(self, namespace: str, bandwidth_bps: int) -> None:
        """대역폭 제한 설정"""
        # 네트워크 인터페이스 찾기
        interface = self._get_namespace_interface(namespace)
        
        if not interface:
            logger.warning(f"No interface found in namespace {namespace}")
            return재시도J계속편집2/2Mapped out remaining plugin system design documentation sections.5초사용자가 "계속"이라고 요청했으므로, Plugin_System_Design.md 문서의 나머지 부분을 이어서 작성하겠습니다. 이전에 3.2.2 I/O 및 네트워크 제한 부분에서 TrafficControlManager 클래스를 작성하다가 중단되었으므로, 그 부분부터 이어서 작성하겠습니다.
남은 섹션들:

3.2.2 I/O 및 네트워크 제한 (계속)
3.2.3 리소스 모니터링
3.3 권한 시스템

3.3.1 권한 모델
3.3.2 권한 검증
3.3.3 동적 권한 요청




플러그인 통신


4.1 IPC 메커니즘
4.2 메시지 프로토콜
4.3 데이터 직렬화



계속해서 높은 품질의 상용 소프트웨어 수준으로 작성하겠습니다.python        # TC 규칙 적용
        try:
            # 기존 규칙 삭제
            subprocess.run([
                "ip", "netns", "exec", namespace,
                "tc", "qdisc", "del", "dev", interface, "root"
            ], capture_output=True)
            
            # HTB qdisc 추가
            subprocess.run([
                "ip", "netns", "exec", namespace,
                "tc", "qdisc", "add", "dev", interface, "root",
                "handle", "1:", "htb", "default", "10"
            ], check=True)
            
            # 클래스 추가
            rate_kbps = bandwidth_bps // 1000
            subprocess.run([
                "ip", "netns", "exec", namespace,
                "tc", "class", "add", "dev", interface,
                "parent", "1:", "classid", "1:10", "htb",
                "rate", f"{rate_kbps}kbit"
            ], check=True)
            
            # 필터 추가
            subprocess.run([
                "ip", "netns", "exec", namespace,
                "tc", "filter", "add", "dev", interface,
                "protocol", "ip", "parent", "1:", "prio", "1",
                "u32", "match", "ip", "src", "0.0.0.0/0",
                "flowid", "1:10"
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to apply traffic control: {e}")
    
    def _get_namespace_interface(self, namespace: str) -> Optional[str]:
        """네임스페이스 인터페이스 찾기"""
        try:
            result = subprocess.run([
                "ip", "netns", "exec", namespace,
                "ip", "link", "show"
            ], capture_output=True, text=True)
            
            # 첫 번째 non-loopback 인터페이스 찾기
            for line in result.stdout.split('\n'):
                if ":" in line and "lo:" not in line:
                    parts = line.split(":")
                    if len(parts) >= 2:
                        return parts[1].strip()
        except Exception as e:
            logger.error(f"Error finding interface: {e}")
        
        return None
3.2.3 리소스 모니터링
pythonclass ResourceMonitor:
    """리소스 사용량 모니터"""
    
    def __init__(self, pid: int):
        self._pid = pid
        self._process = psutil.Process(pid)
        self._metrics_history: List[ResourceMetrics] = []
        self._alerts: List[ResourceAlert] = []
        self._monitoring = False
        self._monitor_task: Optional[asyncio.Task] = None
    
    async def start_monitoring(self, interval: float = 1.0) -> None:
        """모니터링 시작"""
        self._monitoring = True
        self._monitor_task = asyncio.create_task(
            self._monitor_loop(interval)
        )
    
    async def stop_monitoring(self) -> None:
        """모니터링 중지"""
        self._monitoring = False
        if self._monitor_task:
            self._monitor_task.cancel()
            try:
                await self._monitor_task
            except asyncio.CancelledError:
                pass
    
    async def _monitor_loop(self, interval: float) -> None:
        """모니터링 루프"""
        while self._monitoring:
            try:
                metrics = await self._collect_metrics()
                self._metrics_history.append(metrics)
                
                # 이력 크기 제한
                if len(self._metrics_history) > 3600:  # 1시간 분량
                    self._metrics_history.pop(0)
                
                # 임계값 확인
                alerts = self._check_thresholds(metrics)
                for alert in alerts:
                    await self._handle_alert(alert)
                
                await asyncio.sleep(interval)
                
            except psutil.NoSuchProcess:
                logger.warning(f"Process {self._pid} no longer exists")
                break
            except Exception as e:
                logger.error(f"Monitoring error: {e}")
    
    async def _collect_metrics(self) -> ResourceMetrics:
        """메트릭 수집"""
        with self._process.oneshot():
            cpu_percent = self._process.cpu_percent()
            memory_info = self._process.memory_info()
            io_counters = self._process.io_counters()
            
            # 자식 프로세스 포함
            children = self._process.children(recursive=True)
            for child in children:
                try:
                    cpu_percent += child.cpu_percent()
                    child_mem = child.memory_info()
                    memory_info = memory_info._replace(
                        rss=memory_info.rss + child_mem.rss,
                        vms=memory_info.vms + child_mem.vms
                    )
                except psutil.NoSuchProcess:
                    pass
        
        return ResourceMetrics(
            timestamp=datetime.utcnow(),
            cpu_percent=cpu_percent,
            memory_rss_mb=memory_info.rss / 1024 / 1024,
            memory_vms_mb=memory_info.vms / 1024 / 1024,
            io_read_bytes=io_counters.read_bytes if io_counters else 0,
            io_write_bytes=io_counters.write_bytes if io_counters else 0,
            num_threads=self._process.num_threads(),
            num_fds=self._process.num_fds() if hasattr(self._process, 'num_fds') else 0
        )
    
    def get_current_metrics(self) -> Optional[ResourceMetrics]:
        """현재 메트릭 반환"""
        return self._metrics_history[-1] if self._metrics_history else None
    
    def get_average_metrics(self, window_seconds: int = 60) -> Optional[ResourceMetrics]:
        """평균 메트릭 계산"""
        if not self._metrics_history:
            return None
        
        cutoff_time = datetime.utcnow() - timedelta(seconds=window_seconds)
        recent_metrics = [
            m for m in self._metrics_history 
            if m.timestamp >= cutoff_time
        ]
        
        if not recent_metrics:
            return None
        
        # 평균 계산
        return ResourceMetrics(
            timestamp=datetime.utcnow(),
            cpu_percent=sum(m.cpu_percent for m in recent_metrics) / len(recent_metrics),
            memory_rss_mb=sum(m.memory_rss_mb for m in recent_metrics) / len(recent_metrics),
            memory_vms_mb=sum(m.memory_vms_mb for m in recent_metrics) / len(recent_metrics),
            io_read_bytes=recent_metrics[-1].io_read_bytes - recent_metrics[0].io_read_bytes,
            io_write_bytes=recent_metrics[-1].io_write_bytes - recent_metrics[0].io_write_bytes,
            num_threads=max(m.num_threads for m in recent_metrics),
            num_fds=max(m.num_fds for m in recent_metrics)
        )

@dataclass
class ResourceMetrics:
    """리소스 메트릭"""
    timestamp: datetime
    cpu_percent: float
    memory_rss_mb: float
    memory_vms_mb: float
    io_read_bytes: int
    io_write_bytes: int
    num_threads: int
    num_fds: int

class ResourceThresholds:
    """리소스 임계값"""
    
    def __init__(self):
        self.cpu_percent_warning = 80
        self.cpu_percent_critical = 95
        self.memory_percent_warning = 80
        self.memory_percent_critical = 95
        self.io_rate_warning_mbps = 50
        self.io_rate_critical_mbps = 100

class ResourceEnforcer:
    """리소스 제한 강제 실행"""
    
    def __init__(self, 
                 monitor: ResourceMonitor,
                 limits: ResourceLimits,
                 thresholds: ResourceThresholds):
        self._monitor = monitor
        self._limits = limits
        self._thresholds = thresholds
        self._enforcement_actions: List[EnforcementAction] = []
    
    async def enforce_limits(self) -> None:
        """리소스 제한 강제"""
        metrics = self._monitor.get_current_metrics()
        if not metrics:
            return
        
        # CPU 제한 확인
        if metrics.cpu_percent > self._limits.cpu_percent:
            await self._throttle_cpu()
        
        # 메모리 제한 확인
        if metrics.memory_rss_mb > self._limits.memory_mb:
            await self._enforce_memory_limit()
        
        # I/O 제한 확인
        io_rate = self._calculate_io_rate(metrics)
        if io_rate > self._limits.disk_io_write_bps:
            await self._throttle_io()
    
    async def _throttle_cpu(self) -> None:
        """CPU 스로틀링"""
        action = EnforcementAction(
            type=EnforcementType.CPU_THROTTLE,
            timestamp=datetime.utcnow(),
            reason="CPU limit exceeded"
        )
        
        # cgroup CPU 제한 강화
        if platform.system() == "Linux":
            cgroup_manager = CGroupV2Manager()
            # 현재 쿼터의 50%로 감소
            cgroup_manager.reduce_cpu_quota(self._monitor._pid, 0.5)
        
        self._enforcement_actions.append(action)
    
    async def _enforce_memory_limit(self) -> None:
        """메모리 제한 강제"""
        action = EnforcementAction(
            type=EnforcementType.MEMORY_LIMIT,
            timestamp=datetime.utcnow(),
            reason="Memory limit exceeded"
        )
        
        # OOM killer 트리거 (극단적 조치)
        if platform.system() == "Linux":
            try:
                # 메모리 압박 시그널 전송
                os.kill(self._monitor._pid, signal.SIGUSR1)
                
                # 잠시 대기 후 여전히 초과하면 강제 종료 고려
                await asyncio.sleep(5)
                metrics = self._monitor.get_current_metrics()
                if metrics and metrics.memory_rss_mb > self._limits.memory_mb * 1.2:
                    # 20% 이상 초과 시 종료 시그널
                    os.kill(self._monitor._pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        
        self._enforcement_actions.append(action)
3.3 권한 시스템
3.3.1 권한 모델
python@dataclass
class Permission:
    """권한 정의"""
    name: str                      # 권한 이름 (예: "filesystem.read")
    resource_type: str             # 리소스 타입 (예: "filesystem")
    action: str                    # 액션 (예: "read")
    constraints: Dict[str, Any]    # 제약 조건
    required: bool = True          # 필수 여부
    reason: Optional[str] = None   # 권한 요구 이유

class PermissionModel:
    """권한 모델 정의"""
    
    # 리소스 타입
    FILESYSTEM = "filesystem"
    NETWORK = "network"
    PROCESS = "process"
    SYSTEM = "system"
    DATABASE = "database"
    CLIPBOARD = "clipboard"
    
    # 파일시스템 권한
    FILESYSTEM_READ = Permission(
        name="filesystem.read",
        resource_type=FILESYSTEM,
        action="read",
        constraints={"paths": ["*"]}
    )
    
    FILESYSTEM_WRITE = Permission(
        name="filesystem.write",
        resource_type=FILESYSTEM,
        action="write",
        constraints={"paths": ["*"]}
    )
    
    FILESYSTEM_DELETE = Permission(
        name="filesystem.delete",
        resource_type=FILESYSTEM,
        action="delete",
        constraints={"paths": ["*"]}
    )
    
    FILESYSTEM_EXECUTE = Permission(
        name="filesystem.execute",
        resource_type=FILESYSTEM,
        action="execute",
        constraints={"paths": ["*"]}
    )
    
    # 네트워크 권한
    NETWORK_HTTP = Permission(
        name="network.http",
        resource_type=NETWORK,
        action="http",
        constraints={"domains": ["*"], "ports": [80, 443]}
    )
    
    NETWORK_SOCKET = Permission(
        name="network.socket",
        resource_type=NETWORK,
        action="socket",
        constraints={"protocols": ["tcp", "udp"], "ports": ["*"]}
    )
    
    # 프로세스 권한
    PROCESS_SPAWN = Permission(
        name="process.spawn",
        resource_type=PROCESS,
        action="spawn",
        constraints={"commands": ["*"]}
    )
    
    PROCESS_SIGNAL = Permission(
        name="process.signal",
        resource_type=PROCESS,
        action="signal",
        constraints={"targets": ["self"]}
    )
    
    # 시스템 권한
    SYSTEM_INFO = Permission(
        name="system.info",
        resource_type=SYSTEM,
        action="info",
        constraints={}
    )
    
    SYSTEM_NOTIFICATIONS = Permission(
        name="system.notifications",
        resource_type=SYSTEM,
        action="notify",
        constraints={"max_per_minute": 10}
    )

class PermissionSet:
    """권한 집합"""
    
    def __init__(self, permissions: List[Permission] = None):
        self._permissions: Dict[str, Permission] = {}
        if permissions:
            for perm in permissions:
                self.add(perm)
    
    def add(self, permission: Permission) -> None:
        """권한 추가"""
        self._permissions[permission.name] = permission
    
    def remove(self, permission_name: str) -> None:
        """권한 제거"""
        self._permissions.pop(permission_name, None)
    
    def has(self, permission_name: str) -> bool:
        """권한 보유 확인"""
        return permission_name in self._permissions
    
    def get(self, permission_name: str) -> Optional[Permission]:
        """권한 조회"""
        return self._permissions.get(permission_name)
    
    def check_constraint(self, 
                        permission_name: str,
                        constraint_key: str,
                        value: Any) -> bool:
        """제약 조건 확인"""
        perm = self.get(permission_name)
        if not perm:
            return False
        
        constraint = perm.constraints.get(constraint_key)
        if constraint is None:
            return True  # 제약 없음
        
        # 와일드카드 처리
        if constraint == ["*"] or constraint == "*":
            return True
        
        # 리스트 제약
        if isinstance(constraint, list):
            if isinstance(value, str):
                # 패턴 매칭
                return any(self._match_pattern(value, pattern) for pattern in constraint)
            else:
                return value in constraint
        
        # 단일 값 제약
        return value == constraint
    
    def _match_pattern(self, value: str, pattern: str) -> bool:
        """패턴 매칭"""
        import fnmatch
        return fnmatch.fnmatch(value, pattern)
    
    def merge(self, other: 'PermissionSet') -> 'PermissionSet':
        """권한 집합 병합"""
        merged = PermissionSet()
        merged._permissions = self._permissions.copy()
        merged._permissions.update(other._permissions)
        return merged
    
    def intersect(self, other: 'PermissionSet') -> 'PermissionSet':
        """권한 집합 교집합"""
        intersected = PermissionSet()
        for name, perm in self._permissions.items():
            if name in other._permissions:
                # 더 제한적인 권한 선택
                intersected.add(self._merge_permissions(perm, other._permissions[name]))
        return intersected
    
    def _merge_permissions(self, perm1: Permission, perm2: Permission) -> Permission:
        """두 권한 병합 (더 제한적인 쪽 선택)"""
        merged_constraints = {}
        
        # 모든 제약 조건 키 수집
        all_keys = set(perm1.constraints.keys()) | set(perm2.constraints.keys())
        
        for key in all_keys:
            const1 = perm1.constraints.get(key)
            const2 = perm2.constraints.get(key)
            
            if const1 is None:
                merged_constraints[key] = const2
            elif const2 is None:
                merged_constraints[key] = const1
            else:
                # 둘 다 있는 경우 교집합
                if isinstance(const1, list) and isinstance(const2, list):
                    merged_constraints[key] = list(set(const1) & set(const2))
                else:
                    # 단순 비교
                    merged_constraints[key] = const1 if const1 == const2 else []
        
        return Permission(
            name=perm1.name,
            resource_type=perm1.resource_type,
            action=perm1.action,
            constraints=merged_constraints,
            required=perm1.required or perm2.required,
            reason=perm1.reason or perm2.reason
        )
3.3.2 권한 검증
pythonclass PermissionValidator:
    """권한 검증기"""
    
    def __init__(self, granted_permissions: PermissionSet):
        self._granted = granted_permissions
        self._validation_cache: Dict[str, bool] = {}
        self._audit_log: List[PermissionAuditEntry] = []
    
    def validate(self,
                required_permission: str,
                context: Optional[PermissionContext] = None) -> ValidationResult:
        """권한 검증"""
        # 캐시 확인
        cache_key = f"{required_permission}:{context}"
        if cache_key in self._validation_cache:
            return ValidationResult(
                allowed=self._validation_cache[cache_key],
                cached=True
            )
        
        # 권한 확인
        permission = self._granted.get(required_permission)
        if not permission:
            self._log_denial(required_permission, "Permission not granted")
            return ValidationResult(allowed=False, reason="Permission not granted")
        
        # 컨텍스트 기반 제약 조건 확인
        if context:
            validation = self._validate_constraints(permission, context)
            if not validation.allowed:
                self._log_denial(required_permission, validation.reason)
                return validation
        
        # 성공
        self._log_approval(required_permission)
        self._validation_cache[cache_key] = True
        return ValidationResult(allowed=True)
    
    def _validate_constraints(self,
                            permission: Permission,
                            context: PermissionContext) -> ValidationResult:
        """제약 조건 검증"""
        for key, value in context.parameters.items():
            if key in permission.constraints:
                if not self._granted.check_constraint(permission.name, key, value):
                    return ValidationResult(
                        allowed=False,
                        reason=f"Constraint violation: {key}={value}"
                    )
        
        return ValidationResult(allowed=True)
    
    def _log_denial(self, permission: str, reason: str) -> None:
        """거부 로깅"""
        entry = PermissionAuditEntry(
            timestamp=datetime.utcnow(),
            permission=permission,
            result="DENIED",
            reason=reason
        )
        self._audit_log.append(entry)
        logger.warning(f"Permission denied: {permission} - {reason}")
    
    def _log_approval(self, permission: str) -> None:
        """승인 로깅"""
        entry = PermissionAuditEntry(
            timestamp=datetime.utcnow(),
            permission=permission,
            result="ALLOWED",
            reason=None
        )
        self._audit_log.append(entry)

class PermissionInterceptor:
    """권한 인터셉터"""
    
    def __init__(self, validator: PermissionValidator):
        self._validator = validator
        self._intercepted_calls: Dict[str, str] = {}  # 함수명 -> 권한 매핑
    
    def require_permission(self, permission: str):
        """권한 요구 데코레이터"""
        def decorator(func):
            # 매핑 저장
            func_name = f"{func.__module__}.{func.__qualname__}"
            self._intercepted_calls[func_name] = permission
            
            @wraps(func)
            def wrapper(*args, **kwargs):
                # 권한 확인
                context = self._extract_context(func, args, kwargs)
                result = self._validator.validate(permission, context)
                
                if not result.allowed:
                    raise PermissionDeniedError(
                        f"Permission '{permission}' required: {result.reason}"
                    )
                
                # 원본 함수 실행
                return func(*args, **kwargs)
            
            return wrapper
        return decorator
    
    def _extract_context(self, func, args, kwargs) -> PermissionContext:
        """함수 호출 컨텍스트 추출"""
        context = PermissionContext()
        
        # 특정 매개변수 추출 (예: 파일 경로)
        sig = inspect.signature(func)
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()
        
        for param_name, param_value in bound.arguments.items():
            if param_name in ['path', 'file_path', 'filename']:
                context.parameters['paths'] = [str(param_value)]
            elif param_name in ['url', 'domain', 'host']:
                context.parameters['domains'] = [str(param_value)]
            elif param_name in ['port']:
                context.parameters['ports'] = [int(param_value)]
        
        return context

class PermissionManager:
    """권한 관리자"""
    
    def __init__(self):
        self._plugin_permissions: Dict[str, PermissionSet] = {}
        self._permission_requests: Dict[str, List[PermissionRequest]] = defaultdict(list)
        self._policy_engine = PermissionPolicyEngine()
    
    def grant_permissions(self,
                         plugin_id: str,
                         permissions: List[Permission]) -> None:
        """권한 부여"""
        if plugin_id not in self._plugin_permissions:
            self._plugin_permissions[plugin_id] = PermissionSet()
        
        for perm in permissions:
            # 정책 확인
            if self._policy_engine.is_allowed(plugin_id, perm):
                self._plugin_permissions[plugin_id].add(perm)
                logger.info(f"Granted permission '{perm.name}' to plugin '{plugin_id}'")
            else:
                logger.warning(
                    f"Permission '{perm.name}' denied by policy for plugin '{plugin_id}'"
                )
    
    def revoke_permission(self, plugin_id: str, permission_name: str) -> None:
        """권한 취소"""
        if plugin_id in self._plugin_permissions:
            self._plugin_permissions[plugin_id].remove(permission_name)
            logger.info(f"Revoked permission '{permission_name}' from plugin '{plugin_id}'")
    
    def get_validator(self, plugin_id: str) -> PermissionValidator:
        """플러그인용 검증기 생성"""
        permissions = self._plugin_permissions.get(plugin_id, PermissionSet())
        return PermissionValidator(permissions)
3.3.3 동적 권한 요청
pythonclass PermissionRequest:
    """권한 요청"""
    
    def __init__(self,
                 plugin_id: str,
                 permission: Permission,
                 justification: str,
                 callback: Optional[Callable[[bool], None]] = None):
        self.id = str(uuid.uuid4())
        self.plugin_id = plugin_id
        self.permission = permission
        self.justification = justification
        self.callback = callback
        self.status = RequestStatus.PENDING
        self.requested_at = datetime.utcnow()
        self.resolved_at: Optional[datetime] = None
        self.resolution_reason: Optional[str] = None

class RequestStatus(Enum):
    """요청 상태"""
    PENDING = auto()
    APPROVED = auto()
    DENIED = auto()
    TIMEOUT = auto()

class DynamicPermissionManager:
    """동적 권한 관리"""
    
    def __init__(self,
                 permission_manager: PermissionManager,
                 ui_service: IUIService):
        self._permission_manager = permission_manager
        self._ui_service = ui_service
        self._pending_requests: Dict[str, PermissionRequest] = {}
        self._request_history: List[PermissionRequest] = []
        self._auto_approve_rules: List[AutoApproveRule] = []
    
    async def request_permission(self,
                               plugin_id: str,
                               permission: Permission,
                               justification: str) -> bool:
        """권한 요청"""
        # 이미 보유한 권한인지 확인
        validator = self._permission_manager.get_validator(plugin_id)
        if validator.validate(permission.name).allowed:
            return True
        
        # 자동 승인 규칙 확인
        if self._check_auto_approve(plugin_id, permission):
            self._permission_manager.grant_permissions(plugin_id, [permission])
            return True
        
        # 권한 요청 생성
        request = PermissionRequest(
            plugin_id=plugin_id,
            permission=permission,
            justification=justification
        )
        
        self._pending_requests[request.id] = request
        
        # UI 알림 표시
        await self._show_permission_dialog(request)
        
        # 응답 대기 (타임아웃 30초)
        try:
            result = await asyncio.wait_for(
                self._wait_for_response(request),
                timeout=30.0
            )
            return result
        except asyncio.TimeoutError:
            request.status = RequestStatus.TIMEOUT
            self._pending_requests.pop(request.id, None)
            return False
    
    async def _show_permission_dialog(self, request: PermissionRequest) -> None:
        """권한 요청 다이얼로그 표시"""
        dialog_data = {
            "title": "Permission Request",
            "plugin_name": self._get_plugin_name(request.plugin_id),
            "permission": {
                "name": request.permission.name,
                "description": self._get_permission_description(request.permission),
                "constraints": request.permission.constraints
            },
            "justification": request.justification,
            "request_id": request.id
        }
        
        await self._ui_service.show_dialog(
            "permission_request",
            dialog_data,
            self._handle_dialog_response
        )
    
    async def _wait_for_response(self, request: PermissionRequest) -> bool:
        """응답 대기"""
        while request.status == RequestStatus.PENDING:
            await asyncio.sleep(0.1)
        
        return request.status == RequestStatus.APPROVED
    
    def _handle_dialog_response(self,
                              request_id: str,
                              approved: bool,
                              remember: bool = False) -> None:
        """다이얼로그 응답 처리"""
        request = self._pending_requests.get(request_id)
        if not request:
            return
        
        # 상태 업데이트
        request.status = RequestStatus.APPROVED if approved else RequestStatus.DENIED
        request.resolved_at = datetime.utcnow()
        
        # 권한 처리
        if approved:
            self._permission_manager.grant_permissions(
                request.plugin_id,
                [request.permission]
            )
            
            # 기억하기 옵션
            if remember:
                self._add_auto_approve_rule(request.plugin_id, request.permission)
        
        # 콜백 실행
        if request.callback:
            request.callback(approved)
        
        # 기록 저장
        self._request_history.append(request)
        self._pending_requests.pop(request_id, None)
    
    def _check_auto_approve(self,
                           plugin_id: str,
                           permission: Permission) -> bool:
        """자동 승인 규칙 확인"""
        for rule in self._auto_approve_rules:
            if rule.matches(plugin_id, permission):
                logger.info(
                    f"Auto-approving permission '{permission.name}' "
                    f"for plugin '{plugin_id}' based on rule"
                )
                return True
        return False
    
    def _add_auto_approve_rule(self,
                              plugin_id: str,
                              permission: Permission) -> None:
        """자동 승인 규칙 추가"""
        rule = AutoApproveRule(
            plugin_id=plugin_id,
            permission_pattern=permission.name,
            constraints=permission.constraints,
            created_at=datetime.utcnow()
        )
        self._auto_approve_rules.append(rule)

@dataclass
class AutoApproveRule:
    """자동 승인 규칙"""
    plugin_id: str
    permission_pattern: str
    constraints: Dict[str, Any]
    created_at: datetime
    expires_at: Optional[datetime] = None
    
    def matches(self, plugin_id: str, permission: Permission) -> bool:
        """규칙 매칭 확인"""
        # 만료 확인
        if self.expires_at and datetime.utcnow() > self.expires_at:
            return False
        
        # 플러그인 ID 확인
        if self.plugin_id != "*" and self.plugin_id != plugin_id:
            return False
        
        # 권한 패턴 매칭
        import fnmatch
        if not fnmatch.fnmatch(permission.name, self.permission_pattern):
            return False
        
        # 제약 조건 확인
        for key, value in self.constraints.items():
            if key not in permission.constraints:
                continue
            
            perm_constraint = permission.constraints[key]
            if isinstance(perm_constraint, list) and isinstance(value, list):
                # 리스트 제약 조건은 부분집합이어야 함
                if not set(perm_constraint).issubset(set(value)):
                    return False
            elif perm_constraint != value:
                return False
        
        return True

4. 플러그인 통신
4.1 IPC 메커니즘
4.1.1 IPC 채널 구현
pythonclass IPCChannel(ABC):
    """IPC 채널 기본 인터페이스"""
    
    @abstractmethod
    async def connect(self) -> None:
        """채널 연결"""
        pass
    
    @abstractmethod
    async def disconnect(self) -> None:
        """채널 연결 해제"""
        pass
    
    @abstractmethod
    async def send(self, message: Message) -> None:
        """메시지 전송"""
        pass
    
    @abstractmethod
    async def receive(self) -> Message:
        """메시지 수신"""
        pass
    
    @abstractmethod
    def is_connected(self) -> bool:
        """연결 상태 확인"""
        pass

class NamedPipeChannel(IPCChannel):
    """명명된 파이프 IPC 채널"""
    
    def __init__(self, pipe_name: str, mode: PipeMode):
        self._pipe_name = pipe_name
        self._mode = mode
        self._pipe_path = self._get_pipe_path(pipe_name)
        self._reader: Optional[asyncio.StreamReader] = None
        self._writer: Optional[asyncio.StreamWriter] = None
        self._connected = False
    
    def _get_pipe_path(self, pipe_name: str) -> str:
        """파이프 경로 생성"""
        if platform.system() == "Windows":
            return f"\\\\.\\pipe\\{pipe_name}"
        else:
            return f"/tmp/{pipe_name}.pipe"
    
    async def connect(self) -> None:
        """파이프 연결"""
        if platform.system() == "Windows":
            await self._connect_windows()
        else:
            await self._connect_unix()
        
        self._connected = True
    
    async def _connect_unix(self) -> None:
        """Unix 도메인 소켓 연결"""
        if self._mode == PipeMode.SERVER:
            # 기존 파이프 제거
            if os.path.exists(self._pipe_path):
                os.unlink(self._pipe_path)
            
            # 서버 소켓 생성
            server = await asyncio.start_unix_server(
                self._handle_client,
                path=self._pipe_path
            )
            
            # 첫 번째 클라이언트 대기
            await self._wait_for_client()
        else:
            # 클라이언트 연결
            self._reader, self._writer = await asyncio.open_unix_connection(
                path=self._pipe_path
            )
    
    async def send(self, message: Message) -> None:
        """메시지 전송"""
        if not self._writer:
            raise IPCError("Not connected")
        
        # 메시지 직렬화
        data = self._serialize_message(message)
        
        # 길이 프리픽스 추가
        length = len(data)
        self._writer.write(length.to_bytes(4, byteorder='big'))
        self._writer.write(data)
        
        await self._writer.drain()
    
    async def receive(self) -> Message:
        """메시지 수신"""
        if not self._reader:
            raise IPCError("Not connected")
        
        # 길이 읽기
        length_bytes = await self._reader.readexactly(4)
        length = int.from_bytes(length_bytes, byteorder='big')
        
        # 데이터 읽기
        data = await self._reader.readexactly(length)
        
        # 역직렬화
        return self._deserialize_message(data)
    
    def _serialize_message(self, message: Message) -> bytes:
        """메시지 직렬화"""
        return pickle.dumps(message)
    
    def _deserialize_message(self, data: bytes) -> Message:
        """메시지 역직렬화"""
        return pickle.loads(data)

class SharedMemoryChannel(IPCChannel):
    """공유 메모리 IPC 채널"""
    
    def __init__(self, shm_name: str, size: int = 1024 * 1024):
        self._shm_name = shm_name
        self._size = size
        self._shm: Optional[SharedMemory] = None
        self._lock_name = f"{shm_name}_lock"
        self._semaphore: Optional[Semaphore] = None
        self._read_offset = 0
        self._write_offset = 0
    
    async def connect(self) -> None:
        """공유 메모리 연결"""
        try:
            # 기존 공유 메모리 연결
            self._shm = SharedMemory(name=self._shm_name)
        except FileNotFoundError:
            # 새 공유 메모리 생성
            self._shm = SharedMemory(name=self._shm_name, create=True, size=self._size)
        
        # 세마포어 생성
        self._semaphore = Semaphore(self._lock_name)
    
    async def send(self, message: Message) -> None:
        """메시지 전송"""
        if not self._shm:
            raise IPCError("Not connected")
        
        data = self._serialize_message(message)
        
        # 세마포어 획득
        async with self._semaphore:
            # 헤더 쓰기 (메시지 길이)
            header = struct.pack('I', len(data))
            self._shm.buf[self._write_offset:self._write_offset + 4] = header
            
            # 데이터 쓰기
            data_start = self._write_offset + 4
            data_end = data_start + len(data)
            
            if data_end > self._size:
                raise IPCError("Message too large for shared memory")
            
            self._shm.buf[data_start:data_end] = data
            
            # 오프셋 업데이트
            self._write_offset = data_end
    
    async def receive(self) -> Message:
        """메시지 수신"""
        if not self._shm:
            raise IPCError("Not connected")
        
        async with self._semaphore:
            # 헤더 읽기
            header = bytes(self._shm.buf[self._read_offset:self._read_offset + 4])
            length = struct.unpack('I', header)[0]
            
            # 데이터 읽기
            data_start = self._read_offset + 4
            data_end = data_start + length
            data = bytes(self._shm.buf[data_start:data_end])
            
            # 오프셋 업데이트
            self._read_offset = data_end
            
            return self._deserialize_message(data)

class SocketChannel(IPCChannel):
    """TCP/UDP 소켓 채널"""
    
    def __init__(self, 
                 host: str, 
                 port: int,
                 protocol: SocketProtocol = SocketProtocol.TCP):
        self._host = host
        self._port = port
        self._protocol = protocol
        self._reader: Optional[asyncio.StreamReader] = None
        self._writer: Optional[asyncio.StreamWriter] = None
        self._socket: Optional[socket.socket] = None
    
    async def connect(self) -> None:
        """소켓 연결"""
        if self._protocol == SocketProtocol.TCP:
            self._reader, self._writer = await asyncio.open_connection(
                self._host, self._port
            )
        else:
            # UDP 소켓
            self._socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self._socket.setblocking(False)
4.1.2 메시지 라우팅
pythonclass MessageRouter:
    """메시지 라우터"""
    
    def __init__(self):
        self._routes: Dict[str, List[RouteHandler]] = defaultdict(list)
        self._middleware: List[MessageMiddleware] = []
        self._error_handlers: List[ErrorHandler] = []
    
    def route(self, pattern: str, handler: RouteHandler) -> None:
        """라우트 등록"""
        self._routes[pattern].append(handler)
    
    def use_middleware(self, middleware: MessageMiddleware) -> None:
        """미들웨어 추가"""
        self._middleware.append(middleware)
    
    async def dispatch(self, message: Message) -> Optional[Response]:
        """메시지 디스패치"""
        try:
            # 미들웨어 처리
            for middleware in self._middleware:
                message = await middleware.process(message)
                if message is None:
                    return None
            
            # 라우트 매칭
            handlers = self._find_handlers(message)
            
            if not handlers:
                raise RouteNotFoundError(f"No handler for message type: {message.type}")
            
            # 핸들러 실행
            for handler in handlers:
                response = await handler(message)
                if response:
                    return response
            
            return None
            
        except Exception as e:
            # 오류 처리
            for error_handler in self._error_handlers:
                handled = await error_handler(e, message)
                if handled:
                    return handled
            raise
    
    def _find_handlers(self, message: Message) -> List[RouteHandler]:
        """메시지에 맞는 핸들러 찾기"""
        handlers = []
        
        # 정확한 매칭
        if message.type in self._routes:
            handlers.extend(self._routes[message.type])
        
        # 패턴 매칭
        for pattern, route_handlers in self._routes.items():
            if self._match_pattern(message.type, pattern):
                handlers.extend(route_handlers)
        
        return handlers
    
    def _match_pattern(self, message_type: str, pattern: str) -> bool:
        """패턴 매칭"""
        # 와일드카드 지원
        import fnmatch
        return fnmatch.fnmatch(message_type, pattern)

class MessageBroker:
    """메시지 브로커"""
    
    def __init__(self):
        self._channels: Dict[str, IPCChannel] = {}
        self._subscriptions: Dict[str, List[str]] = defaultdict(list)
        self._message_queue: asyncio.Queue[Tuple[str, Message]] = asyncio.Queue()
        self._running = False
    
    def register_channel(self, channel_id: str, channel: IPCChannel) -> None:
        """채널 등록"""
        self._channels[channel_id] = channel
    
    def subscribe(self, channel_id: str, topic: str) -> None:
        """토픽 구독"""
        self._subscriptions[topic].append(channel_id)
    
    async def publish(self, topic: str, message: Message) -> None:
        """메시지 발행"""
        subscribers = self._subscriptions.get(topic, [])
        
        for channel_id in subscribers:
            await self._message_queue.put((channel_id, message))
    
    async def start(self) -> None:
        """브로커 시작"""
        self._running = True
        
        # 메시지 처리 태스크
        tasks = [
            asyncio.create_task(self._process_messages()),
            asyncio.create_task(self._monitor_channels())
        ]
        
        await asyncio.gather(*tasks)
    
    async def _process_messages(self) -> None:
        """메시지 처리 루프"""
        while self._running:
            try:
                channel_id, message = await self._message_queue.get()
                
                channel = self._channels.get(channel_id)
                if channel and channel.is_connected():
                    try:
                        await channel.send(message)
                    except Exception as e:
                        logger.error(f"Failed to send message to {channel_id}: {e}")
                
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Message processing error: {e}")
4.2 메시지 프로토콜
4.2.1 메시지 구조
python@dataclass
class Message:
    """기본 메시지 구조"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    type: str = ""
    timestamp: datetime = field(default_factory=datetime.utcnow)
    source: Optional[str] = None
    destination: Optional[str] = None
    correlation_id: Optional[str] = None
    headers: Dict[str, Any] = field(default_factory=dict)
    payload: Any = None
    
    def reply_to(self, response_payload: Any) -> 'Message':
        """응답 메시지 생성"""
        return Message(
            type=f"{self.type}.response",
            correlation_id=self.id,
            destination=self.source,
            payload=response_payload
        )

# 메시지 타입 정의
class MessageType:
    """표준 메시지 타입"""
    
    # 시스템 메시지
    SYSTEM_PING = "system.ping"
    SYSTEM_PONG = "system.pong"
    SYSTEM_SHUTDOWN = "system.shutdown"
    SYSTEM_ERROR = "system.error"
    
    # 플러그인 메시지
    PLUGIN_LOAD = "plugin.load"
    PLUGIN_UNLOAD = "plugin.unload"
    PLUGIN_ACTIVATE = "plugin.activate"
    PLUGIN_DEACTIVATE = "plugin.deactivate"
    
    # 명령 메시지
    COMMAND_EXECUTE = "command.execute"
    COMMAND_RESULT = "command.result"
    
    # 이벤트 메시지
    EVENT_PUBLISH = "event.publish"
    EVENT_SUBSCRIBE = "event.subscribe"
    EVENT_UNSUBSCRIBE = "event.unsubscribe"
    
    # 데이터 메시지
    DATA_REQUEST = "data.request"
    DATA_RESPONSE = "data.response"
    DATA_STREAM_START = "data.stream.start"
    DATA_STREAM_CHUNK = "data.stream.chunk"
    DATA_STREAM_END = "data.stream.end"

# 구체적 메시지 타입
@dataclass
class CommandMessage(Message):
    """명령 메시지"""
    command_id: str = ""
    command_name: str = ""
    parameters: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        self.type = MessageType.COMMAND_EXECUTE

@dataclass
class EventMessage(Message):
    """이벤트 메시지"""
    event_name: str = ""
    event_data: Any = None
    
    def __post_init__(self):
        self.type = MessageType.EVENT_PUBLISH

@dataclass
class ErrorMessage(Message):
    """오류 메시지"""
    error_code: str = ""
    error_message: str = ""
    stack_trace: Optional[str] = None
    
    def __post_init__(self):
        self.type = MessageType.SYSTEM_ERROR

# 메시지 빌더
class MessageBuilder:
    """메시지 빌더"""
    
    def __init__(self):
        self._message = Message()
    
    def with_type(self, message_type: str) -> 'MessageBuilder':
        """메시지 타입 설정"""
        self._message.type = message_type
        return self
    
    def with_source(self, source: str) -> 'MessageBuilder':
        """소스 설정"""
        self._message.source = source
        return self
    
    def with_destination(self, destination: str) -> 'MessageBuilder':
        """목적지 설정"""
        self._message.destination = destination
        return self
    
    def with_correlation_id(self, correlation_id: str) -> 'MessageBuilder':
        """상관 ID 설정"""
        self._message.correlation_id = correlation_id
        return self
    
    def with_header(self, key: str, value: Any) -> 'MessageBuilder':
        """헤더 추가"""
        self._message.headers[key] = value
        return self
    
    def with_payload(self, payload: Any) -> 'MessageBuilder':
        """페이로드 설정"""
        self._message.payload = payload
        return self
    
    def build(self) -> Message:
        """메시지 생성"""
        return self._message
4.2.2 프로토콜 핸들러
pythonclass ProtocolHandler(ABC):
    """프로토콜 핸들러 인터페이스"""
    
    @abstractmethod
    async def handle_message(self, message: Message) -> Optional[Message]:
        """메시지 처리"""
        pass
    
    @abstractmethod
    def can_handle(self, message: Message) -> bool:
        """처리 가능 여부"""
        pass

class PluginProtocolHandler(ProtocolHandler):
    """플러그인 프로토콜 핸들러"""
    
    def __init__(self, plugin_manager: IPluginManager):
        self._plugin_manager = plugin_manager
        self._handlers = {
            MessageType.PLUGIN_LOAD: self._handle_load,
            MessageType.PLUGIN_UNLOAD: self._handle_unload,
            MessageType.PLUGIN_ACTIVATE: self._handle_activate,
            MessageType.PLUGIN_DEACTIVATE: self._handle_deactivate
        }
    
    def can_handle(self, message: Message) -> bool:
        """처리 가능 여부"""
        return message.type in self._handlers
    
    async def handle_message(self, message: Message) -> Optional[Message]:
        """메시지 처리"""
        handler = self._handlers.get(message.type)
        if not handler:
            return None
        
        try:
            result = await handler(message)
            return message.reply_to(result)
        except Exception as e:
            return ErrorMessage(
                correlation_id=message.id,
                error_code="PLUGIN_ERROR",
                error_message=str(e)
            )
    
    async def _handle_load(self, message: Message) -> Dict[str, Any]:
        """플러그인 로드 처리"""
        plugin_id = message.payload.get('plugin_id')
        if not plugin_id:
            raise ValueError("plugin_id required")
        
        plugin = await self._plugin_manager.load_plugin(plugin_id)
        
        return {
            'status': 'loaded',
            'plugin_id': plugin_id,
            'version': plugin.version
        }

class CommandProtocolHandler(ProtocolHandler):
    """명령 프로토콜 핸들러"""
    
    def __init__(self, command_registry: CommandRegistry):
        self._command_registry = command_registry
    
    def can_handle(self, message: Message) -> bool:
        """처리 가능 여부"""
        return message.type == MessageType.COMMAND_EXECUTE
    
    async def handle_message(self, message: Message) -> Optional[Message]:
        """명령 실행"""
        if not isinstance(message, CommandMessage):
            return ErrorMessage(
                error_code="INVALID_MESSAGE",
                error_message="Expected CommandMessage"
            )
        
        command = self._command_registry.get(message.command_name)
        if not command:
            return ErrorMessage(
                error_code="COMMAND_NOT_FOUND",
                error_message=f"Command '{message.command_name}' not found"
            )
        
        try:
            # 명령 실행
            result = await command.execute(**message.parameters)
            
            # 결과 메시지 생성
            return Message(
                type=MessageType.COMMAND_RESULT,
                correlation_id=message.id,
                payload={
                    'command_id': message.command_id,
                    'result': result,
                    'status': 'success'
                }
            )
        except Exception as e:
            return ErrorMessage(
                correlation_id=message.id,
                error_code="COMMAND_EXECUTION_ERROR",
                error_message=str(e),
                stack_trace=traceback.format_exc()
            )

class StreamProtocolHandler(ProtocolHandler):
    """스트림 프로토콜 핸들러"""
    
    def __init__(self):
        self._active_streams: Dict[str, StreamContext] = {}
    
    def can_handle(self, message: Message) -> bool:
        """처리 가능 여부"""
        return message.type.startswith("data.stream.")
    
    async def handle_message(self, message: Message) -> Optional[Message]:
        """스트림 메시지 처리"""
        stream_id = message.headers.get('stream_id')
        
        if message.type == MessageType.DATA_STREAM_START:
            return await self._handle_stream_start(message, stream_id)
        elif message.type == MessageType.DATA_STREAM_CHUNK:
            return await self._handle_stream_chunk(message, stream_id)
        elif message.type == MessageType.DATA_STREAM_END:
            return await self._handle_stream_end(message, stream_id)
        
        return None
    
    async def _handle_stream_start(self,
                                  message: Message,
                                  stream_id: str) -> Optional[Message]:
        """스트림 시작 처리"""
        if stream_id in self._active_streams:
            return ErrorMessage(
                error_code="STREAM_EXISTS",
                error_message=f"Stream {stream_id} already exists"
            )
        
        context = StreamContext(
            stream_id=stream_id,
            total_size=message.headers.get('total_size'),
            chunk_size=message.headers.get('chunk_size', 8192)
        )
        
        self._active_streams[stream_id] = context
        
        return Message(
            type="data.stream.ready",
            correlation_id=message.id,
            headers={'stream_id': stream_id}
        )
4.3 데이터 직렬화
4.3.1 직렬화 전략
pythonclass SerializationFormat(Enum):
    """직렬화 형식"""
    JSON = "json"
    MSGPACK = "msgpack"
    PROTOBUF = "protobuf"
    PICKLE = "pickle"
    CBOR = "cbor"

class ISerializer(ABC):
    """직렬화 인터페이스"""
    
    @abstractmethod
    def serialize(self, obj: Any) -> bytes:
        """객체 직렬화"""
        pass
    
    @abstractmethod
    def deserialize(self, data: bytes, type_hint: Optional[Type] = None) -> Any:
        """객체 역직렬화"""
        pass
    
    @property
    @abstractmethod
    def format(self) -> SerializationFormat:
        """직렬화 형식"""
        pass

class JsonSerializer(ISerializer):
    """JSON 직렬화"""
    
    def __init__(self):
        self._encoder = PluginMessageEncoder()
        self._decoder = PluginMessageDecoder()
    
    @property
    def format(self) -> SerializationFormat:
        return SerializationFormat.JSON
    
    def serialize(self, obj: Any) -> bytes:
        """JSON 직렬화"""
        return json.dumps(obj, cls=self._encoder).encode('utf-8')
    
    def deserialize(self, data: bytes, type_hint: Optional[Type] = None) -> Any:
        """JSON 역직렬화"""
        json_data = json.loads(data.decode('utf-8'))
        
        if type_hint:
            return self._decoder.decode_typed(json_data, type_hint)
        return json_data

class PluginMessageEncoder(json.JSONEncoder):
    """플러그인 메시지 JSON 인코더"""
    
    def default(self, obj):
        # datetime 처리
        if isinstance(obj, datetime):
            return {
                '__type__': 'datetime',
                'value': obj.isoformat()
            }
        
        # Path 처리
        elif isinstance(obj, Path):
            return {
                '__type__': 'path',
                'value': str(obj)
            }
        
        # Enum 처리
        elif isinstance(obj, Enum):
            return {
                '__type__': 'enum',
                'class': f"{obj.__class__.__module__}.{obj.__class__.__name__}",
                'value': obj.value
            }
        
        # dataclass 처리
        elif is_dataclass(obj):
            return {
                '__type__': 'dataclass',
                'class': f"{obj.__class__.__module__}.{obj.__class__.__name__}",
                'fields': asdict(obj)
            }
        
        # 기본 처리
        return super().default(obj)

class MsgPackSerializer(ISerializer):
    """MessagePack 직렬화"""
    
    def __init__(self):
        import msgpack
        self._msgpack = msgpack
    
    @property
    def format(self) -> SerializationFormat:
        return SerializationFormat.MSGPACK
    
    def serialize(self, obj: Any) -> bytes:
        """MessagePack 직렬화"""
        return self._msgpack.packb(
            obj,
            use_bin_type=True,
            default=self._encode_custom
        )
    
    def deserialize(self, data: bytes, type_hint: Optional[Type] = None) -> Any:
        """MessagePack 역직렬화"""
        return self._msgpack.unpackb(
            data,
            raw=False,
            object_hook=self._decode_custom
        )
    
    def _encode_custom(self, obj):
        """커스텀 타입 인코딩"""
        if isinstance(obj, datetime):
            return {'__datetime__': obj.isoformat()}
        elif isinstance(obj, Path):
            return {'__path__': str(obj)}
        elif is_dataclass(obj):
            return {
                '__dataclass__': {
                    'type': f"{obj.__class__.__module__}.{obj.__class__.__name__}",
                    'data': asdict(obj)
                }
            }
        raise TypeError(f"Object of type {type(obj)} is not serializable")

class ProtobufSerializer(ISerializer):
    """Protocol Buffers 직렬화"""
    
    def __init__(self, proto_registry: ProtoRegistry):
        self._proto_registry = proto_registry
    
    @property
    def format(self) -> SerializationFormat:
        return SerializationFormat.PROTOBUF
    
    def serialize(self, obj: Any) -> bytes:
        """Protobuf 직렬화"""
        # 프로토 메시지로 변환
        proto_type = self._proto_registry.get_proto_type(type(obj))
        if not proto_type:
            raise SerializationError(f"No proto type for {type(obj)}")
        
        proto_message = self._to_proto(obj, proto_type)
        return proto_message.SerializeToString()
    
    def deserialize(self, data: bytes, type_hint: Optional[Type] = None) -> Any:
        """Protobuf 역직렬화"""
        if not type_hint:
            raise SerializationError("Type hint required for protobuf deserialization")
        
        proto_type = self._proto_registry.get_proto_type(type_hint)
        if not proto_type:
            raise SerializationError(f"No proto type for {type_hint}")
        
        proto_message = proto_type()
        proto_message.ParseFromString(data)
        
        return self._from_proto(proto_message, type_hint)
4.3.2 스키마 검증
pythonclass SchemaValidator:
    """스키마 검증기"""
    
    def __init__(self):
        self._schemas: Dict[str, Dict[str, Any]] = {}
        self._validators: Dict[str, Any] = {}
    
    def register_schema(self, message_type: str, schema: Dict[str, Any]) -> None:
        """스키마 등록"""
        self._schemas[message_type] = schema
        
        # JSON Schema 검증기 생성
        from jsonschema import Draft7Validator
        self._validators[message_type] = Draft7Validator(schema)
    
    def validate(self, message: Message) -> ValidationResult:
        """메시지 검증"""
        schema = self._schemas.get(message.type)
        if not schema:
            return ValidationResult(
                valid=True,
                warnings=["No schema defined for message type"]
            )
        
        validator = self._validators[message.type]
        errors = list(validator.iter_errors(message.payload))
        
        if errors:
            return ValidationResult(
                valid=False,
                errors=[str(e) for e in errors]
            )
        
        return ValidationResult(valid=True)

# 메시지 스키마 정의
MESSAGE_SCHEMAS = {
    MessageType.COMMAND_EXECUTE: {
        "type": "object",
        "properties": {
            "command_name": {"type": "string"},
            "parameters": {"type": "object"}
        },
        "required": ["command_name"]
    },
    
    MessageType.EVENT_PUBLISH: {
        "type": "object",
        "properties": {
            "event_name": {"type": "string"},
            "event_data": {}
        },
        "required": ["event_name"]
    },
    
    MessageType.DATA_REQUEST: {
        "type": "object",
        "properties": {
            "query": {"type": "string"},
            "filters": {"type": "object"},
            "limit": {"type": "integer", "minimum": 1},
            "offset": {"type": "integer", "minimum": 0}
        },
        "required": ["query"]
    }
}
4.3.3 압축 및 암호화
pythonclass MessageCompressor:
    """메시지 압축"""
    
    def __init__(self, compression_level: int = 6):
        self._compression_level = compression_level
        self._compressors = {
            'gzip': self._gzip_compress,
            'zstd': self._zstd_compress,
            'lz4': self._lz4_compress
        }
    
    def compress(self, data: bytes, algorithm: str = 'gzip') -> Tuple[bytes, Dict[str, Any]]:
        """데이터 압축"""
        compressor = self._compressors.get(algorithm)
        if not compressor:
            raise ValueError(f"Unknown compression algorithm: {algorithm}")
        
        compressed = compressor(data)
        
        metadata = {
            'original_size': len(data),
            'compressed_size': len(compressed),
            'algorithm': algorithm,
            'compression_ratio': len(compressed) / len(data)
        }
        
        return compressed, metadata
    
    def decompress(self, data: bytes, algorithm: str) -> bytes:
        """데이터 압축 해제"""
        if algorithm == 'gzip':
            return gzip.decompress(data)
        elif algorithm == 'zstd':
            import zstandard
            return zstandard.ZstdDecompressor().decompress(data)
        elif algorithm == 'lz4':
            import lz4.frame
            return lz4.frame.decompress(data)
        else:
            raise ValueError(f"Unknown compression algorithm: {algorithm}")
    
    def _gzip_compress(self, data: bytes) -> bytes:
        """GZIP 압축"""
        return gzip.compress(data, compresslevel=self._compression_level)

class MessageEncryptor:
    """메시지 암호화"""
    
    def __init__(self, key_manager: IKeyManager):
        self._key_manager = key_manager
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
        self._backend = default_backend()
    
    def encrypt(self, 
               data: bytes, 
               recipient: str) -> Tuple[bytes, Dict[str, Any]]:
        """데이터 암호화"""
        # 수신자 공개키 획득
        public_key = self._key_manager.get_public_key(recipient)
        
        # 세션 키 생성
        session_key = os.urandom(32)  # 256-bit key
        iv = os.urandom(16)  # 128-bit IV
        
        # 데이터 암호화 (AES-GCM)
        cipher = Cipher(
            algorithms.AES(session_key),
            modes.GCM(iv),
            backend=self._backend
        )
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(data) + encryptor.finalize()
        
        # 세션 키 암호화 (RSA)
        encrypted_session_key = public_key.encrypt(
            session_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # 메타데이터
        metadata = {
            'algorithm': 'AES-256-GCM',
            'key_algorithm': 'RSA-OAEP',
            'iv': base64.b64encode(iv).decode(),
            'session_key': base64.b64encode(encrypted_session_key).decode(),
            'tag': base64.b64encode(encryptor.tag).decode()
        }
        
        return ciphertext, metadata
    
    def decrypt(self, 
               data: bytes, 
               metadata: Dict[str, Any]) -> bytes:
        """데이터 복호화"""
        # 개인키로 세션 키 복호화
        private_key = self._key_manager.get_private_key()
        encrypted_session_key = base64.b64decode(metadata['session_key'])
        
        session_key = private_key.decrypt(
            encrypted_session_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # 데이터 복호화
        iv = base64.b64decode(metadata['iv'])
        tag = base64.b64decode(metadata['tag'])
        
        cipher = Cipher(
            algorithms.AES(session_key),
            modes.GCM(iv, tag),
            backend=self._backend
        )
        decryptor = cipher.decryptor()
        
        return decryptor.update(data) + decryptor.finalize()

class SecureMessageTransport:
    """보안 메시지 전송"""
    
    def __init__(self,
                 serializer: ISerializer,
                 compressor: MessageCompressor,
                 encryptor: MessageEncryptor):
        self._serializer = serializer
        self._compressor = compressor
        self._encryptor = encryptor
    
    async def prepare_message(self, 
                            message: Message,
                            recipient: str,
                            compress: bool = True,
                            encrypt: bool = True) -> bytes:
        """메시지 준비"""
        # 직렬화
        data = self._serializer.serialize(message)
        
        # 압축
        if compress and len(data) > 1024:  # 1KB 이상만 압축
            data, compression_metadata = self._compressor.compress(data)
            message.headers['compression'] = compression_metadata
        
        # 암호화
        if encrypt:
            data, encryption_metadata = self._encryptor.encrypt(data, recipient)
            message.headers['encryption'] = encryption_metadata
        
        return data
    
    async def process_message(self, 
                            data: bytes,
                            headers: Dict[str, Any]) -> Message:
        """메시지 처리"""
        # 복호화
        if 'encryption' in headers:
            data = self._encryptor.decrypt(data, headers['encryption'])
        
        # 압축 해제
        if 'compression' in headers:
            data = self._compressor.decompress(
                data, 
                headers['compression']['algorithm']
            )
        
        # 역직렬화
        return self._serializer.deserialize(data, Message)

이상으로 플러그인 시스템의 상세 설계를 완료했습니다. 이 설계는 다음과 같은 핵심 특징을 포함합니다:

강력한 격리: 프로세스, 컨테이너, VM 수준의 다양한 격리 옵션
세밀한 권한 제어: 리소스별, 액션별 권한 관리 및 동적 권한 요청
효율적인 IPC: 다양한 통신 채널과 메시지 라우팅
확장 가능한 프로토콜: 유연한 메시지 구조와 다양한 직렬화 옵션
보안 통신: 암호화 및 압축을 통한 안전한 데이터 전송

이 설계를 기반으로 안전하고 확장 가능한 플러그인 시스템을 구현할 수 있습