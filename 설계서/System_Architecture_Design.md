# System Architecture Design

## 목차
1. [아키텍처 개요](#1-아키텍처-개요)
   - 1.1 [Clean Architecture 원칙](#11-clean-architecture-원칙)
   - 1.2 [계층 구조](#12-계층-구조)
   - 1.3 [데이터 플로우](#13-데이터-플로우)
2. [컴포넌트 설계](#2-컴포넌트-설계)
   - 2.1 [Presentation Layer](#21-presentation-layer)
   - 2.2 [Application Layer](#22-application-layer)
   - 2.3 [Domain Layer](#23-domain-layer)
   - 2.4 [Infrastructure Layer](#24-infrastructure-layer)
3. [시퀀스 다이어그램](#3-시퀀스-다이어그램)
   - 3.1 [플러그인 로딩 시퀀스](#31-플러그인-로딩-시퀀스)
   - 3.2 [명령 실행 시퀀스](#32-명령-실행-시퀀스)
   - 3.3 [데이터 조회 시퀀스](#33-데이터-조회-시퀀스)
4. [클래스 다이어그램](#4-클래스-다이어그램)
   - 4.1 [Core 클래스 구조](#41-core-클래스-구조)
   - 4.2 [Plugin 클래스 구조](#42-plugin-클래스-구조)
   - 4.3 [Data Access 클래스 구조](#43-data-access-클래스-구조)

---

## 1. 아키텍처 개요

### 1.1 Clean Architecture 원칙

#### 1.1.1 의존성 규칙 (Dependency Rule)
```
┌─────────────────────────────────────────────────────────┐
│                  External Frameworks                     │
│  ┌─────────────────────────────────────────────────┐   │
│  │              Interface Adapters                  │   │
│  │  ┌─────────────────────────────────────────┐   │   │
│  │  │         Application Business          │   │   │
│  │  │  ┌─────────────────────────────┐     │   │   │
│  │  │  │   Enterprise Business      │     │   │   │
│  │  │  │      (Domain)             │     │   │   │
│  │  │  └─────────────────────────────┘     │   │   │
│  │  └─────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────┐   │
└─────────────────────────────────────────────────────────┘
        ← Dependencies point inward only →
```

#### 1.1.2 핵심 원칙 구현
```python
# 의존성 역전 원칙 (DIP) 구현
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable

@runtime_checkable
class IRepository(Protocol):
    """도메인 계층에서 정의하는 리포지토리 인터페이스"""
    async def find_by_id(self, entity_id: str) -> Optional[Entity]:
        ...
    
    async def save(self, entity: Entity) -> Entity:
        ...

# 도메인 서비스는 추상화에만 의존
class DomainService:
    def __init__(self, repository: IRepository):
        self._repository = repository  # 인터페이스에만 의존
    
    async def execute_business_logic(self, entity_id: str) -> Result:
        entity = await self._repository.find_by_id(entity_id)
        # 비즈니스 로직 수행
        return Result(entity)

# 인프라 계층에서 구체적 구현 제공
class SqlRepository:
    """IRepository의 구체적 구현"""
    async def find_by_id(self, entity_id: str) -> Optional[Entity]:
        # SQL 쿼리 실행
        pass
    
    async def save(self, entity: Entity) -> Entity:
        # SQL INSERT/UPDATE 실행
        pass
```

#### 1.1.3 경계 보호 (Boundary Protection)
```python
# 경계 인터페이스 정의
class IBoundary(ABC):
    """계층 간 경계를 정의하는 인터페이스"""
    
    @abstractmethod
    async def execute(self, request: Request) -> Response:
        """경계를 통과하는 유일한 메서드"""
        pass

# DTO를 통한 데이터 전달
@dataclass(frozen=True)
class CreatePanelRequest:
    """Presentation → Application 경계 DTO"""
    panel_type: str
    title: str
    position: Dict[str, int]
    
    def to_command(self) -> CreatePanelCommand:
        """Application 계층의 Command로 변환"""
        return CreatePanelCommand(
            panel_type=PanelType(self.panel_type),
            title=self.title,
            position=Position(**self.position)
        )

@dataclass(frozen=True)
class PanelResponse:
    """Application → Presentation 경계 DTO"""
    id: str
    type: str
    title: str
    state: str
    
    @classmethod
    def from_entity(cls, panel: Panel) -> 'PanelResponse':
        """Domain Entity로부터 생성"""
        return cls(
            id=str(panel.id),
            type=panel.type.value,
            title=panel.title,
            state=panel.state.value
        )
```

### 1.2 계층 구조

#### 1.2.1 계층별 책임과 구성
```yaml
Presentation Layer:
  책임:
    - UI 렌더링 및 사용자 상호작용
    - 입력 검증 (형식적)
    - 프레젠테이션 로직
  
  구성요소:
    Views:
      - MainWindow
      - PanelView
      - DialogView
    
    Presenters:
      - MainPresenter
      - PanelPresenter
      - PluginPresenter
    
    ViewModels:
      - WorkspaceViewModel
      - PanelViewModel
      - SettingsViewModel

Application Layer:
  책임:
    - Use Case 조정
    - 트랜잭션 경계 관리
    - 보안 검증
  
  구성요소:
    Use Cases:
      - CreatePanelUseCase
      - LoadPluginUseCase
      - SaveWorkspaceUseCase
    
    Services:
      - AuthenticationService
      - NotificationService
      - EventDispatcher
    
    DTOs:
      - Request/Response 객체
      - Command/Query 객체

Domain Layer:
  책임:
    - 핵심 비즈니스 규칙
    - 엔티티 무결성 보장
    - 도메인 이벤트 발생
  
  구성요소:
    Entities:
      - Panel
      - Plugin
      - Workspace
    
    Value Objects:
      - PanelId
      - PluginVersion
      - Position
    
    Domain Services:
      - PanelLayoutService
      - PluginCompatibilityService

Infrastructure Layer:
  책임:
    - 외부 시스템 통합
    - 데이터 영속성
    - 기술적 서비스 제공
  
  구성요소:
    Repositories:
      - PanelRepository
      - PluginRepository
      - WorkspaceRepository
    
    External Services:
      - FileSystemService
      - DatabaseService
      - CacheService
```

#### 1.2.2 계층 간 통신 규칙
```python
# 계층 간 통신 인터페이스
class IUseCase(ABC, Generic[TRequest, TResponse]):
    """Application 계층의 Use Case 인터페이스"""
    
    @abstractmethod
    async def execute(self, request: TRequest) -> TResponse:
        pass

class IPresenter(ABC, Generic[TResponse]):
    """Presentation 계층의 Presenter 인터페이스"""
    
    @abstractmethod
    def present(self, response: TResponse) -> None:
        pass

# 계층 간 통신 구현
class CreatePanelUseCase(IUseCase[CreatePanelRequest, PanelResponse]):
    def __init__(self,
                 panel_repository: IPanelRepository,
                 event_publisher: IEventPublisher):
        self._repository = panel_repository
        self._event_publisher = event_publisher
    
    async def execute(self, request: CreatePanelRequest) -> PanelResponse:
        # 도메인 엔티티 생성
        panel = Panel.create(
            type=PanelType(request.panel_type),
            title=request.title,
            position=Position(request.x, request.y)
        )
        
        # 영속성 계층에 저장
        saved_panel = await self._repository.save(panel)
        
        # 도메인 이벤트 발행
        await self._event_publisher.publish(
            PanelCreatedEvent(panel_id=saved_panel.id)
        )
        
        # DTO로 변환하여 반환
        return PanelResponse.from_entity(saved_panel)
```

### 1.3 데이터 플로우

#### 1.3.1 요청/응답 플로우
```
User Input → View → Presenter → Use Case → Domain Service → Repository
     ↑                                                            ↓
UI Update ← Presenter ← Response ← Use Case ← Domain Model ← Database
```

#### 1.3.2 이벤트 기반 플로우
```python
# 이벤트 기반 아키텍처 구현
class EventBus:
    """중앙 이벤트 버스"""
    
    def __init__(self):
        self._handlers: Dict[Type[Event], List[Callable]] = defaultdict(list)
        self._middleware: List[Callable] = []
    
    def subscribe(self, event_type: Type[Event], handler: Callable) -> None:
        """이벤트 핸들러 등록"""
        self._handlers[event_type].append(handler)
    
    async def publish(self, event: Event) -> None:
        """이벤트 발행"""
        # 미들웨어 처리
        for middleware in self._middleware:
            event = await middleware(event)
        
        # 핸들러 실행
        handlers = self._handlers.get(type(event), [])
        await asyncio.gather(*[handler(event) for handler in handlers])

# 도메인 이벤트 정의
@dataclass(frozen=True)
class DomainEvent(Event):
    aggregate_id: str
    occurred_at: datetime = field(default_factory=datetime.utcnow)
    version: int = 1

@dataclass(frozen=True)
class PanelCreatedEvent(DomainEvent):
    panel_type: str
    title: str
    position: Dict[str, int]

# 이벤트 핸들러
class PanelEventHandler:
    def __init__(self, notification_service: INotificationService):
        self._notification_service = notification_service
    
    async def handle_panel_created(self, event: PanelCreatedEvent) -> None:
        await self._notification_service.notify(
            f"Panel '{event.title}' created successfully"
        )
```

#### 1.3.3 CQRS 패턴 구현
```python
# Command와 Query 분리
class ICommand(ABC):
    """명령 인터페이스"""
    pass

class IQuery(ABC):
    """쿼리 인터페이스"""
    pass

class ICommandHandler(ABC, Generic[TCommand]):
    """명령 핸들러 인터페이스"""
    
    @abstractmethod
    async def handle(self, command: TCommand) -> None:
        pass

class IQueryHandler(ABC, Generic[TQuery, TResult]):
    """쿼리 핸들러 인터페이스"""
    
    @abstractmethod
    async def handle(self, query: TQuery) -> TResult:
        pass

# Command 구현
@dataclass(frozen=True)
class CreatePanelCommand(ICommand):
    panel_type: PanelType
    title: str
    position: Position

class CreatePanelCommandHandler(ICommandHandler[CreatePanelCommand]):
    def __init__(self, repository: IPanelRepository):
        self._repository = repository
    
    async def handle(self, command: CreatePanelCommand) -> None:
        panel = Panel.create(
            type=command.panel_type,
            title=command.title,
            position=command.position
        )
        await self._repository.save(panel)

# Query 구현
@dataclass(frozen=True)
class GetPanelByIdQuery(IQuery):
    panel_id: str

class GetPanelByIdQueryHandler(IQueryHandler[GetPanelByIdQuery, Panel]):
    def __init__(self, repository: IPanelRepository):
        self._repository = repository
    
    async def handle(self, query: GetPanelByIdQuery) -> Panel:
        return await self._repository.find_by_id(query.panel_id)
```

---

## 2. 컴포넌트 설계

### 2.1 Presentation Layer

#### 2.1.1 View 컴포넌트 명세
```python
# 기본 View 인터페이스
class IView(ABC):
    """모든 View의 기본 인터페이스"""
    
    @property
    @abstractmethod
    def presenter(self) -> Optional[IPresenter]:
        """연결된 Presenter"""
        pass
    
    @presenter.setter
    @abstractmethod
    def presenter(self, presenter: IPresenter) -> None:
        pass
    
    @abstractmethod
    def initialize(self) -> None:
        """View 초기화"""
        pass
    
    @abstractmethod
    def show(self) -> None:
        """View 표시"""
        pass
    
    @abstractmethod
    def hide(self) -> None:
        """View 숨기기"""
        pass
    
    @abstractmethod
    def dispose(self) -> None:
        """리소스 정리"""
        pass

# 구체적 View 구현
class PanelView(QWidget, IView):
    """패널 뷰 구현"""
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._presenter: Optional[IPanelPresenter] = None
        self._setup_ui()
    
    def _setup_ui(self) -> None:
        """UI 컴포넌트 초기화"""
        self.layout = QVBoxLayout(self)
        
        # 헤더 영역
        self.header = PanelHeader(self)
        self.header.close_requested.connect(self._on_close_requested)
        self.header.minimize_requested.connect(self._on_minimize_requested)
        
        # 컨텐츠 영역
        self.content = QStackedWidget(self)
        
        # 상태바
        self.status_bar = PanelStatusBar(self)
        
        # 레이아웃 구성
        self.layout.addWidget(self.header)
        self.layout.addWidget(self.content, 1)
        self.layout.addWidget(self.status_bar)
    
    @property
    def presenter(self) -> Optional[IPanelPresenter]:
        return self._presenter
    
    @presenter.setter
    def presenter(self, presenter: IPanelPresenter) -> None:
        self._presenter = presenter
        self._bind_events()
    
    def _bind_events(self) -> None:
        """Presenter와 이벤트 바인딩"""
        if self._presenter:
            self.header.title_changed.connect(
                lambda title: self._presenter.on_title_changed(title)
            )
    
    def set_title(self, title: str) -> None:
        """패널 제목 설정"""
        self.header.set_title(title)
    
    def set_content(self, widget: QWidget) -> None:
        """패널 컨텐츠 설정"""
        self.content.addWidget(widget)
        self.content.setCurrentWidget(widget)
    
    def update_status(self, message: str, level: StatusLevel) -> None:
        """상태 메시지 업데이트"""
        self.status_bar.show_message(message, level)
```

#### 2.1.2 Widget 계층 구조
```python
# Widget 계층 구조 정의
class BaseWidget(QWidget):
    """모든 커스텀 위젯의 기본 클래스"""
    
    style_changed = pyqtSignal(dict)
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._style_properties: Dict[str, Any] = {}
        self._bindings: List[Binding] = []
    
    def bind_property(self, 
                     property_name: str,
                     source: QObject,
                     source_property: str) -> Binding:
        """속성 바인딩"""
        binding = Binding(self, property_name, source, source_property)
        self._bindings.append(binding)
        return binding
    
    def apply_style(self, style: Dict[str, Any]) -> None:
        """스타일 적용"""
        self._style_properties.update(style)
        self._update_style()
        self.style_changed.emit(self._style_properties)
    
    @abstractmethod
    def _update_style(self) -> None:
        """스타일 업데이트 구현"""
        pass

# 복합 위젯 구현
class CompositeWidget(BaseWidget):
    """여러 위젯을 포함하는 복합 위젯"""
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._children: List[BaseWidget] = []
        self._layout_manager: Optional[LayoutManager] = None
    
    def add_child(self, widget: BaseWidget) -> None:
        """자식 위젯 추가"""
        self._children.append(widget)
        widget.setParent(self)
        if self._layout_manager:
            self._layout_manager.add_widget(widget)
    
    def remove_child(self, widget: BaseWidget) -> None:
        """자식 위젯 제거"""
        if widget in self._children:
            self._children.remove(widget)
            widget.setParent(None)
            if self._layout_manager:
                self._layout_manager.remove_widget(widget)
    
    def set_layout_manager(self, manager: LayoutManager) -> None:
        """레이아웃 매니저 설정"""
        self._layout_manager = manager
        manager.apply_to(self)

# 특수 목적 위젯
class DockableWidget(CompositeWidget):
    """도킹 가능한 위젯"""
    
    dock_state_changed = pyqtSignal(DockState)
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._dock_state = DockState.FLOATING
        self._dock_constraints = DockConstraints()
    
    def set_dock_constraints(self, constraints: DockConstraints) -> None:
        """도킹 제약 조건 설정"""
        self._dock_constraints = constraints
    
    def dock_to(self, target: QWidget, position: DockPosition) -> bool:
        """특정 위치에 도킹"""
        if self._can_dock_to(target, position):
            self._perform_docking(target, position)
            self._dock_state = DockState.DOCKED
            self.dock_state_changed.emit(self._dock_state)
            return True
        return False
```

#### 2.1.3 이벤트 처리 메커니즘
```python
# 이벤트 처리 시스템
class EventProcessor:
    """중앙 이벤트 처리기"""
    
    def __init__(self):
        self._handlers: Dict[str, List[EventHandler]] = defaultdict(list)
        self._filters: List[EventFilter] = []
        self._event_queue: Queue[Event] = Queue()
        self._processing = False
    
    def register_handler(self, 
                        event_type: str, 
                        handler: EventHandler,
                        priority: int = 0) -> None:
        """이벤트 핸들러 등록"""
        self._handlers[event_type].append((priority, handler))
        self._handlers[event_type].sort(key=lambda x: x[0], reverse=True)
    
    def add_filter(self, filter: EventFilter) -> None:
        """이벤트 필터 추가"""
        self._filters.append(filter)
    
    async def process_event(self, event: Event) -> None:
        """이벤트 처리"""
        # 필터 적용
        for filter in self._filters:
            if not filter.should_process(event):
                return
            event = filter.transform(event)
        
        # 핸들러 실행
        handlers = self._handlers.get(event.type, [])
        for priority, handler in handlers:
            try:
                result = await handler.handle(event)
                if result == EventResult.STOP_PROPAGATION:
                    break
            except Exception as e:
                logger.error(f"Error in event handler: {e}")

# 이벤트 핸들러 체인
class EventHandlerChain:
    """이벤트 핸들러 체인"""
    
    def __init__(self):
        self._handlers: List[IEventHandler] = []
    
    def add(self, handler: IEventHandler) -> 'EventHandlerChain':
        """핸들러 추가"""
        self._handlers.append(handler)
        return self
    
    async def execute(self, event: Event) -> EventResult:
        """체인 실행"""
        for handler in self._handlers:
            result = await handler.handle(event)
            if result != EventResult.CONTINUE:
                return result
        return EventResult.SUCCESS

# UI 이벤트 매핑
class UIEventMapper:
    """UI 이벤트를 도메인 이벤트로 매핑"""
    
    def __init__(self):
        self._mappings: Dict[Type[QEvent], Callable] = {}
    
    def register_mapping(self, 
                        qt_event_type: Type[QEvent],
                        mapper: Callable[[QEvent], Optional[Event]]) -> None:
        """이벤트 매핑 등록"""
        self._mappings[qt_event_type] = mapper
    
    def map_event(self, qt_event: QEvent) -> Optional[Event]:
        """Qt 이벤트를 도메인 이벤트로 변환"""
        mapper = self._mappings.get(type(qt_event))
        if mapper:
            return mapper(qt_event)
        return None
```

### 2.2 Application Layer

#### 2.2.1 Controller 설계
```python
# Application Controller
class ApplicationController:
    """애플리케이션 전체 흐름 제어"""
    
    def __init__(self,
                 command_bus: ICommandBus,
                 query_bus: IQueryBus,
                 event_bus: IEventBus):
        self._command_bus = command_bus
        self._query_bus = query_bus
        self._event_bus = event_bus
        self._use_case_factory = UseCaseFactory()
    
    async def execute_use_case(self,
                              use_case_name: str,
                              request: Any) -> Result[Any]:
        """Use Case 실행"""
        try:
            # Use Case 인스턴스 생성
            use_case = self._use_case_factory.create(use_case_name)
            
            # 실행 컨텍스트 생성
            context = ExecutionContext(
                user_id=self._get_current_user_id(),
                correlation_id=generate_correlation_id(),
                timestamp=datetime.utcnow()
            )
            
            # Use Case 실행
            with self._create_transaction_scope():
                response = await use_case.execute(request, context)
                
                # 성공 이벤트 발행
                await self._event_bus.publish(
                    UseCaseExecutedEvent(
                        use_case=use_case_name,
                        status="success",
                        context=context
                    )
                )
                
                return Result.success(response)
                
        except ValidationError as e:
            return Result.failure(e.errors)
        except DomainException as e:
            return Result.failure(str(e))
        except Exception as e:
            logger.error(f"Unexpected error in use case: {e}")
            return Result.failure("Internal error occurred")

# Panel Controller
class PanelController:
    """패널 관련 작업 제어"""
    
    def __init__(self,
                 panel_service: IPanelService,
                 layout_engine: ILayoutEngine,
                 event_publisher: IEventPublisher):
        self._panel_service = panel_service
        self._layout_engine = layout_engine
        self._event_publisher = event_publisher
    
    async def create_panel(self, request: CreatePanelRequest) -> PanelResponse:
        """패널 생성"""
        # 권한 확인
        if not self._has_permission("panel.create"):
            raise PermissionDeniedError("Cannot create panel")
        
        # 레이아웃 유효성 검증
        if not self._layout_engine.can_add_panel(request.position):
            raise InvalidLayoutError("Invalid panel position")
        
        # 패널 생성
        panel = await self._panel_service.create_panel(
            type=request.panel_type,
            title=request.title,
            position=request.position
        )
        
        # 레이아웃 업데이트
        await self._layout_engine.add_panel(panel)
        
        # 이벤트 발행
        await self._event_publisher.publish(
            PanelCreatedEvent(panel_id=panel.id)
        )
        
        return PanelResponse.from_entity(panel)
```

#### 2.2.2 Service 인터페이스
```python
# Application Service 인터페이스
class IApplicationService(ABC):
    """애플리케이션 서비스 기본 인터페이스"""
    
    @abstractmethod
    async def initialize(self) -> None:
        """서비스 초기화"""
        pass
    
    @abstractmethod
    async def shutdown(self) -> None:
        """서비스 종료"""
        pass

# 인증 서비스
class IAuthenticationService(IApplicationService):
    """인증 서비스 인터페이스"""
    
    @abstractmethod
    async def authenticate(self, credentials: Credentials) -> AuthResult:
        """사용자 인증"""
        pass
    
    @abstractmethod
    async def authorize(self, user_id: str, permission: str) -> bool:
        """권한 확인"""
        pass
    
    @abstractmethod
    async def create_session(self, user_id: str) -> Session:
        """세션 생성"""
        pass
    
    @abstractmethod
    async def validate_session(self, session_id: str) -> bool:
        """세션 유효성 검증"""
        pass

# 알림 서비스
class INotificationService(IApplicationService):
    """알림 서비스 인터페이스"""
    
    @abstractmethod
    async def notify(self,
                    recipient: str,
                    message: str,
                    level: NotificationLevel = NotificationLevel.INFO) -> None:
        """알림 전송"""
        pass
    
    @abstractmethod
    async def broadcast(self,
                       message: str,
                       level: NotificationLevel = NotificationLevel.INFO) -> None:
        """전체 알림"""
        pass
    
    @abstractmethod
    def subscribe(self,
                 subscriber: str,
                 handler: NotificationHandler) -> Subscription:
        """알림 구독"""
        pass

# 플러그인 관리 서비스
class IPluginManagementService(IApplicationService):
    """플러그인 관리 서비스 인터페이스"""
    
    @abstractmethod
    async def discover_plugins(self, directory: Path) -> List[PluginMetadata]:
        """플러그인 탐색"""
        pass
    
    @abstractmethod
    async def load_plugin(self, plugin_id: str) -> Plugin:
        """플러그인 로드"""
        pass
    
    @abstractmethod
    async def unload_plugin(self, plugin_id: str) -> None:
        """플러그인 언로드"""
        pass
    
    @abstractmethod
    async def get_plugin_status(self, plugin_id: str) -> PluginStatus:
        """플러그인 상태 조회"""
        pass
```

#### 2.2.3 Command/Query 패턴
```python
# Command Bus 구현
class CommandBus(ICommandBus):
    """Command Bus 구현체"""
    
    def __init__(self):
        self._handlers: Dict[Type[ICommand], ICommandHandler] = {}
        self._middleware: List[ICommandMiddleware] = []
    
    def register_handler(self,
                        command_type: Type[ICommand],
                        handler: ICommandHandler) -> None:
        """핸들러 등록"""
        if command_type in self._handlers:
            raise DuplicateHandlerError(f"Handler for {command_type} already registered")
        self._handlers[command_type] = handler
    
    def add_middleware(self, middleware: ICommandMiddleware) -> None:
        """미들웨어 추가"""
        self._middleware.append(middleware)
    
    async def dispatch(self, command: ICommand) -> None:
        """Command 실행"""
        handler = self._handlers.get(type(command))
        if not handler:
            raise HandlerNotFoundError(f"No handler for {type(command)}")
        
        # 미들웨어 체인 실행
        async def execute():
            await handler.handle(command)
        
        chain = execute
        for middleware in reversed(self._middleware):
            chain = partial(middleware.execute, command, chain)
        
        await chain()

# Query Bus 구현
class QueryBus(IQueryBus):
    """Query Bus 구현체"""
    
    def __init__(self):
        self._handlers: Dict[Type[IQuery], IQueryHandler] = {}
        self._cache: Optional[IQueryCache] = None
    
    def register_handler(self,
                        query_type: Type[IQuery],
                        handler: IQueryHandler) -> None:
        """핸들러 등록"""
        self._handlers[query_type] = handler
    
    def set_cache(self, cache: IQueryCache) -> None:
        """캐시 설정"""
        self._cache = cache
    
    async def dispatch(self, query: IQuery) -> Any:
        """Query 실행"""
        # 캐시 확인
        if self._cache and isinstance(query, ICacheable):
            cache_key = query.get_cache_key()
            cached_result = await self._cache.get(cache_key)
            if cached_result is not None:
                return cached_result
        
        # 핸들러 실행
        handler = self._handlers.get(type(query))
        if not handler:
            raise HandlerNotFoundError(f"No handler for {type(query)}")
        
        result = await handler.handle(query)
        
        # 결과 캐싱
        if self._cache and isinstance(query, ICacheable):
            await self._cache.set(cache_key, result, query.get_ttl())
        
        return result

# Command/Query 예제
@dataclass(frozen=True)
class UpdatePanelTitleCommand(ICommand):
    """패널 제목 업데이트 명령"""
    panel_id: str
    new_title: str
    updated_by: str

class UpdatePanelTitleHandler(ICommandHandler[UpdatePanelTitleCommand]):
    """패널 제목 업데이트 핸들러"""
    
    def __init__(self,
                 repository: IPanelRepository,
                 event_publisher: IEventPublisher):
        self._repository = repository
        self._event_publisher = event_publisher
    
    async def handle(self, command: UpdatePanelTitleCommand) -> None:
        # 패널 조회
        panel = await self._repository.find_by_id(command.panel_id)
        if not panel:
            raise EntityNotFoundError(f"Panel {command.panel_id} not found")
        
        # 제목 업데이트
        old_title = panel.title
        panel.update_title(command.new_title)
        
        # 저장
        await self._repository.save(panel)
        
        # 이벤트 발행
        await self._event_publisher.publish(
            PanelTitleUpdatedEvent(
                panel_id=command.panel_id,
                old_title=old_title,
                new_title=command.new_title,
                updated_by=command.updated_by
            )
        )
```

### 2.3 Domain Layer

#### 2.3.1 Entity 모델
```python
# Base Entity
class Entity(ABC):
    """모든 엔티티의 기본 클래스"""
    
    def __init__(self, id: EntityId):
        self._id = id
        self._version = 1
        self._events: List[DomainEvent] = []
        self._created_at = datetime.utcnow()
        self._updated_at = self._created_at
    
    @property
    def id(self) -> EntityId:
        return self._id
    
    @property
    def version(self) -> int:
        return self._version
    
    def add_domain_event(self, event: DomainEvent) -> None:
        """도메인 이벤트 추가"""
        self._events.append(event)
    
    def clear_events(self) -> List[DomainEvent]:
        """이벤트 반환 및 초기화"""
        events = self._events[:]
        self._events.clear()
        return events
    
    def increment_version(self) -> None:
        """버전 증가"""
        self._version += 1
        self._updated_at = datetime.utcnow()
    
    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Entity):
            return False
        return self._id == other._id
    
    def __hash__(self) -> int:
        return hash(self._id)

# Panel Entity
class Panel(Entity):
    """패널 엔티티"""
    
    def __init__(self,
                 id: PanelId,
                 type: PanelType,
                 title: str,
                 position: Position,
                 size: Size,
                 state: PanelState = PanelState.NORMAL):
        super().__init__(id)
        self._type = type
        self._title = title
        self._position = position
        self._size = size
        self._state = state
        self._content: Optional[PanelContent] = None
        self._metadata: Dict[str, Any] = {}
    
    @classmethod
    def create(cls,
              type: PanelType,
              title: str,
              position: Position,
              size: Optional[Size] = None) -> 'Panel':
        """패널 생성 팩토리 메서드"""
        panel_id = PanelId.generate()
        default_size = size or Size.default_for_type(type)
        
        panel = cls(
            id=panel_id,
            type=type,
            title=title,
            position=position,
            size=default_size
        )
        
        panel.add_domain_event(
            PanelCreatedEvent(
                aggregate_id=str(panel_id),
                panel_type=type.value,
                title=title,
                position=position.to_dict()
            )
        )
        
        return panel
    
    def update_title(self, new_title: str) -> None:
        """제목 업데이트"""
        if not new_title or len(new_title) > 100:
            raise DomainException("Invalid title")
        
        old_title = self._title
        self._title = new_title
        self.increment_version()
        
        self.add_domain_event(
            PanelTitleChangedEvent(
                aggregate_id=str(self.id),
                old_title=old_title,
                new_title=new_title
            )
        )
    
    def move_to(self, new_position: Position) -> None:
        """위치 이동"""
        if not new_position.is_valid():
            raise DomainException("Invalid position")
        
        old_position = self._position
        self._position = new_position
        self.increment_version()
        
        self.add_domain_event(
            PanelMovedEvent(
                aggregate_id=str(self.id),
                old_position=old_position.to_dict(),
                new_position=new_position.to_dict()
            )
        )
    
    def resize(self, new_size: Size) -> None:
        """크기 변경"""
        if not new_size.is_valid_for_type(self._type):
            raise DomainException(f"Invalid size for panel type {self._type}")
        
        old_size = self._size
        self._size = new_size
        self.increment_version()
        
        self.add_domain_event(
            PanelResizedEvent(
                aggregate_id=str(self.id),
                old_size=old_size.to_dict(),
                new_size=new_size.to_dict()
            )
        )
    
    def minimize(self) -> None:
        """최소화"""
        if self._state == PanelState.MINIMIZED:
            return
        
        self._state = PanelState.MINIMIZED
        self.increment_version()
        
        self.add_domain_event(
            PanelMinimizedEvent(aggregate_id=str(self.id))
        )
    
    def maximize(self) -> None:
        """최대화"""
        if self._state == PanelState.MAXIMIZED:
            return
        
        self._state = PanelState.MAXIMIZED
        self.increment_version()
        
        self.add_domain_event(
            PanelMaximizedEvent(aggregate_id=str(self.id))
        )
    
    def restore(self) -> None:
        """원래 크기로 복원"""
        if self._state == PanelState.NORMAL:
            return
        
        self._state = PanelState.NORMAL
        self.increment_version()
        
        self.add_domain_event(
            PanelRestoredEvent(aggregate_id=str(self.id))
        )

# Plugin Entity
class Plugin(Entity):
    """플러그인 엔티티"""
    
    def __init__(self,
                 id: PluginId,
                 name: str,
                 version: PluginVersion,
                 metadata: PluginMetadata):
        super().__init__(id)
        self._name = name
        self._version = version
        self._metadata = metadata
        self._state = PluginState.UNLOADED
        self._dependencies: List[PluginDependency] = []
        self._permissions: Set[Permission] = set()
    
    def can_load(self, loaded_plugins: List['Plugin']) -> bool:
        """로드 가능 여부 확인"""
        # 의존성 확인
        for dependency in self._dependencies:
            if not self._is_dependency_satisfied(dependency, loaded_plugins):
                return False
        
        # 충돌 확인
        for plugin in loaded_plugins:
            if self._conflicts_with(plugin):
                return False
        
        return True
    
    def load(self) -> None:
        """플러그인 로드"""
        if self._state != PluginState.UNLOADED:
            raise DomainException(f"Cannot load plugin in state {self._state}")
        
        self._state = PluginState.LOADING
        self.increment_version()
        
        self.add_domain_event(
            PluginLoadingEvent(aggregate_id=str(self.id))
        )
    
    def activate(self) -> None:
        """플러그인 활성화"""
        if self._state != PluginState.LOADED:
            raise DomainException(f"Cannot activate plugin in state {self._state}")
        
        self._state = PluginState.ACTIVE
        self.increment_version()
        
        self.add_domain_event(
            PluginActivatedEvent(aggregate_id=str(self.id))
        )
```

#### 2.3.2 Value Object
```python
# Base Value Object
@dataclass(frozen=True)
class ValueObject(ABC):
    """모든 Value Object의 기본 클래스"""
    
    def __post_init__(self):
        """생성 후 유효성 검증"""
        self.validate()
    
    @abstractmethod
    def validate(self) -> None:
        """유효성 검증"""
        pass

# Panel ID Value Object
@dataclass(frozen=True)
class PanelId(ValueObject):
    """패널 ID"""
    value: str
    
    def validate(self) -> None:
        if not self.value:
            raise ValueError("Panel ID cannot be empty")
        if not self._is_valid_uuid(self.value):
            raise ValueError("Panel ID must be a valid UUID")
    
    @staticmethod
    def _is_valid_uuid(value: str) -> bool:
        try:
            uuid.UUID(value)
            return True
        except ValueError:
            return False
    
    @classmethod
    def generate(cls) -> 'PanelId':
        """새 ID 생성"""
        return cls(str(uuid.uuid4()))
    
    def __str__(self) -> str:
        return self.value

# Position Value Object
@dataclass(frozen=True)
class Position(ValueObject):
    """위치 정보"""
    x: int
    y: int
    z: int = 0
    
    def validate(self) -> None:
        if self.x < 0 or self.y < 0:
            raise ValueError("Position coordinates must be non-negative")
        if self.z < 0:
            raise ValueError("Z-index must be non-negative")
    
    def is_valid(self) -> bool:
        """위치 유효성 확인"""
        return self.x >= 0 and self.y >= 0 and self.z >= 0
    
    def translate(self, dx: int, dy: int, dz: int = 0) -> 'Position':
        """위치 이동"""
        return Position(self.x + dx, self.y + dy, self.z + dz)
    
    def distance_to(self, other: 'Position') -> float:
        """다른 위치까지의 거리"""
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            (self.z - other.z) ** 2
        )
    
    def to_dict(self) -> Dict[str, int]:
        """딕셔너리로 변환"""
        return {"x": self.x, "y": self.y, "z": self.z}

# Size Value Object
@dataclass(frozen=True)
class Size(ValueObject):
    """크기 정보"""
    width: int
    height: int
    
    MIN_WIDTH = 100
    MIN_HEIGHT = 100
    MAX_WIDTH = 4096
    MAX_HEIGHT = 4096
    
    def validate(self) -> None:
        if not (self.MIN_WIDTH <= self.width <= self.MAX_WIDTH):
            raise ValueError(f"Width must be between {self.MIN_WIDTH} and {self.MAX_WIDTH}")
        if not (self.MIN_HEIGHT <= self.height <= self.MAX_HEIGHT):
            raise ValueError(f"Height must be between {self.MIN_HEIGHT} and {self.MAX_HEIGHT}")
    
    def is_valid_for_type(self, panel_type: PanelType) -> bool:
        """패널 타입에 대한 유효성 확인"""
        constraints = PANEL_SIZE_CONSTRAINTS.get(panel_type)
        if not constraints:
            return True
        
        return (constraints.min_width <= self.width <= constraints.max_width and
                constraints.min_height <= self.height <= constraints.max_height)
    
    @classmethod
    def default_for_type(cls, panel_type: PanelType) -> 'Size':
        """패널 타입별 기본 크기"""
        defaults = {
            PanelType.EDITOR: cls(800, 600),
            PanelType.TERMINAL: cls(800, 300),
            PanelType.EXPLORER: cls(300, 600),
            PanelType.OUTPUT: cls(800, 200)
        }
        return defaults.get(panel_type, cls(400, 300))
    
    def scale(self, factor: float) -> 'Size':
        """크기 조정"""
        return Size(
            int(self.width * factor),
            int(self.height * factor)
        )
    
    def to_dict(self) -> Dict[str, int]:
        """딕셔너리로 변환"""
        return {"width": self.width, "height": self.height}

# Plugin Version Value Object
@dataclass(frozen=True)
class PluginVersion(ValueObject):
    """플러그인 버전"""
    major: int
    minor: int
    patch: int
    prerelease: Optional[str] = None
    
    def validate(self) -> None:
        if self.major < 0 or self.minor < 0 or self.patch < 0:
            raise ValueError("Version numbers must be non-negative")
        
        if self.prerelease:
            if not re.match(r'^[a-zA-Z0-9\-\.]+$', self.prerelease):
                raise ValueError("Invalid prerelease format")
    
    @classmethod
    def parse(cls, version_string: str) -> 'PluginVersion':
        """문자열에서 버전 파싱"""
        pattern = r'^(\d+)\.(\d+)\.(\d+)(?:-([a-zA-Z0-9\-\.]+))?$'
        match = re.match(pattern, version_string)
        
        if not match:
            raise ValueError(f"Invalid version format: {version_string}")
        
        major, minor, patch, prerelease = match.groups()
        return cls(
            major=int(major),
            minor=int(minor),
            patch=int(patch),
            prerelease=prerelease
        )
    
    def is_compatible_with(self, required: 'PluginVersion') -> bool:
        """호환성 확인"""
        # 메이저 버전이 다르면 비호환
        if self.major != required.major:
            return False
        
        # 마이너 버전이 낮으면 비호환
        if self.minor < required.minor:
            return False
        
        # 마이너 버전이 같고 패치 버전이 낮으면 비호환
        if self.minor == required.minor and self.patch < required.patch:
            return False
        
        return True
    
    def __str__(self) -> str:
        version = f"{self.major}.{self.minor}.{self.patch}"
        if self.prerelease:
            version += f"-{self.prerelease}"
        return version
```

#### 2.3.3 Domain Service
```python
# Domain Service 인터페이스
class IDomainService(ABC):
    """도메인 서비스 기본 인터페이스"""
    pass

# Panel Layout Service
class PanelLayoutService(IDomainService):
    """패널 레이아웃 도메인 서비스"""
    
    def __init__(self):
        self._layout_rules = LayoutRules()
    
    def validate_layout(self, panels: List[Panel]) -> LayoutValidationResult:
        """레이아웃 유효성 검증"""
        errors = []
        warnings = []
        
        # 중첩 검사
        for i, panel1 in enumerate(panels):
            for panel2 in panels[i + 1:]:
                if self._panels_overlap(panel1, panel2):
                    errors.append(
                        LayoutError(f"Panels {panel1.id} and {panel2.id} overlap")
                    )
        
        # 경계 검사
        for panel in panels:
            if not self._is_within_bounds(panel):
                errors.append(
                    LayoutError(f"Panel {panel.id} is out of bounds")
                )
        
        # 최소 크기 검사
        for panel in panels:
            if not self._meets_minimum_size(panel):
                warnings.append(
                    LayoutWarning(f"Panel {panel.id} is below minimum size")
                )
        
        return LayoutValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings
        )
    
    def calculate_optimal_layout(self,
                               panels: List[Panel],
                               container_size: Size) -> Dict[PanelId, Position]:
        """최적 레이아웃 계산"""
        # 패널 우선순위 정렬
        sorted_panels = sorted(panels, key=lambda p: p.priority, reverse=True)
        
        # 레이아웃 알고리즘 적용
        layout = {}
        occupied_regions = []
        
        for panel in sorted_panels:
            position = self._find_best_position(
                panel,
                container_size,
                occupied_regions
            )
            layout[panel.id] = position
            occupied_regions.append(Region(position, panel.size))
        
        return layout
    
    def _panels_overlap(self, panel1: Panel, panel2: Panel) -> bool:
        """패널 중첩 확인"""
        rect1 = Rectangle(panel1.position, panel1.size)
        rect2 = Rectangle(panel2.position, panel2.size)
        return rect1.intersects(rect2)
    
    def _is_within_bounds(self, panel: Panel) -> bool:
        """경계 내 위치 확인"""
        return (panel.position.x >= 0 and
                panel.position.y >= 0 and
                panel.position.x + panel.size.width <= WORKSPACE_WIDTH and
                panel.position.y + panel.size.height <= WORKSPACE_HEIGHT)

# Plugin Compatibility Service
class PluginCompatibilityService(IDomainService):
    """플러그인 호환성 도메인 서비스"""
    
    def check_compatibility(self,
                          plugin: Plugin,
                          existing_plugins: List[Plugin]) -> CompatibilityResult:
        """플러그인 호환성 확인"""
        issues = []
        
        # API 버전 확인
        if not self._check_api_version(plugin):
            issues.append(
                CompatibilityIssue(
                    type=IssueType.API_VERSION,
                    severity=Severity.ERROR,
                    message=f"Plugin requires API version {plugin.required_api_version}"
                )
            )
        
        # 의존성 확인
        for dependency in plugin.dependencies:
            if not self._check_dependency(dependency, existing_plugins):
                issues.append(
                    CompatibilityIssue(
                        type=IssueType.DEPENDENCY,
                        severity=Severity.ERROR,
                        message=f"Missing dependency: {dependency}"
                    )
                )
        
        # 충돌 확인
        for existing in existing_plugins:
            conflicts = self._check_conflicts(plugin, existing)
            issues.extend(conflicts)
        
        return CompatibilityResult(
            is_compatible=all(issue.severity != Severity.ERROR for issue in issues),
            issues=issues
        )
    
    def resolve_dependencies(self,
                           plugin: Plugin,
                           available_plugins: List[Plugin]) -> DependencyResolution:
        """의존성 해결"""
        required = []
        optional = []
        conflicts = []
        
        # 필수 의존성
        for dep in plugin.dependencies:
            if dep.is_required:
                matching = self._find_matching_plugin(dep, available_plugins)
                if matching:
                    required.append(matching)
                else:
                    return DependencyResolution(
                        success=False,
                        error=f"Cannot resolve required dependency: {dep}"
                    )
            else:
                matching = self._find_matching_plugin(dep, available_plugins)
                if matching:
                    optional.append(matching)
        
        # 순환 의존성 확인
        if self._has_circular_dependency(plugin, required + optional):
            return DependencyResolution(
                success=False,
                error="Circular dependency detected"
            )
        
        return DependencyResolution(
            success=True,
            required_plugins=required,
            optional_plugins=optional
        )

# Workspace Organization Service
class WorkspaceOrganizationService(IDomainService):
    """워크스페이스 구성 도메인 서비스"""
    
    def organize_workspace(self,
                         workspace: Workspace,
                         strategy: OrganizationStrategy) -> Workspace:
        """워크스페이스 정리"""
        if strategy == OrganizationStrategy.GRID:
            return self._organize_grid(workspace)
        elif strategy == OrganizationStrategy.CASCADE:
            return self._organize_cascade(workspace)
        elif strategy == OrganizationStrategy.TILE:
            return self._organize_tile(workspace)
        else:
            raise ValueError(f"Unknown organization strategy: {strategy}")
    
    def _organize_grid(self, workspace: Workspace) -> Workspace:
        """그리드 형태로 정리"""
        panels = workspace.panels
        if not panels:
            return workspace
        
        # 그리드 크기 계산
        count = len(panels)
        cols = math.ceil(math.sqrt(count))
        rows = math.ceil(count / cols)
        
        # 패널 크기 계산
        panel_width = workspace.size.width // cols
        panel_height = workspace.size.height // rows
        
        # 패널 배치
        for i, panel in enumerate(panels):
            row = i // cols
            col = i % cols
            
            new_position = Position(
                x=col * panel_width,
                y=row * panel_height
            )
            new_size = Size(panel_width, panel_height)
            
            panel.move_to(new_position)
            panel.resize(new_size)
        
        return workspace
```

### 2.4 Infrastructure Layer

#### 2.4.1 Repository 구현
```python
# Base Repository
class BaseRepository(IRepository[TEntity, TId], ABC):
    """리포지토리 기본 구현"""
    
    def __init__(self, 
                 db_context: IDbContext,
                 mapper: IEntityMapper[TEntity]):
        self._db_context = db_context
        self._mapper = mapper
        self._cache: Dict[TId, TEntity] = {}
    
    async def find_by_id(self, id: TId) -> Optional[TEntity]:
        """ID로 엔티티 조회"""
        # 캐시 확인
        if id in self._cache:
            return self._cache[id]
        
        # DB 조회
        async with self._db_context.session() as session:
            record = await session.get(self._get_table_class(), str(id))
            if not record:
                return None
            
            # 엔티티로 변환
            entity = self._mapper.to_entity(record)
            
            # 캐시 저장
            self._cache[id] = entity
            
            return entity
    
    async def find_all(self, specification: ISpecification) -> List[TEntity]:
        """조건에 맞는 모든 엔티티 조회"""
        async with self._db_context.session() as session:
            query = session.query(self._get_table_class())
            
            # Specification 적용
            query = specification.apply_to(query)
            
            records = await query.all()
            return [self._mapper.to_entity(record) for record in records]
    
    async def save(self, entity: TEntity) -> TEntity:
        """엔티티 저장"""
        async with self._db_context.session() as session:
            # DB 레코드로 변환
            record = self._mapper.to_record(entity)
            
            # Upsert 수행
            await session.merge(record)
            await session.commit()
            
            # 버전 증가
            entity.increment_version()
            
            # 캐시 업데이트
            self._cache[entity.id] = entity
            
            # 도메인 이벤트 발행
            await self._publish_events(entity)
            
            return entity
    
    async def delete(self, id: TId) -> bool:
        """엔티티 삭제"""
        async with self._db_context.session() as session:
            record = await session.get(self._get_table_class(), str(id))
            if not record:
                return False
            
            await session.delete(record)
            await session.commit()
            
            # 캐시에서 제거
            self._cache.pop(id, None)
            
            return True
    
    @abstractmethod
    def _get_table_class(self) -> Type:
        """테이블 클래스 반환"""
        pass
    
    async def _publish_events(self, entity: TEntity) -> None:
        """도메인 이벤트 발행"""
        events = entity.clear_events()
        for event in events:
            await self._db_context.event_publisher.publish(event)

# Panel Repository 구현
class PanelRepository(BaseRepository[Panel, PanelId]):
    """패널 리포지토리 구현"""
    
    def __init__(self,
                 db_context: IDbContext,
                 mapper: IPanelMapper,
                 cache_manager: ICacheManager):
        super().__init__(db_context, mapper)
        self._cache_manager = cache_manager
    
    def _get_table_class(self) -> Type:
        return PanelTable
    
    async def find_by_workspace(self, workspace_id: str) -> List[Panel]:
        """워크스페이스별 패널 조회"""
        cache_key = f"panels:workspace:{workspace_id}"
        
        # 캐시 확인
        cached = await self._cache_manager.get(cache_key)
        if cached:
            return cached
        
        # DB 조회
        async with self._db_context.session() as session:
            records = await session.query(PanelTable).filter(
                PanelTable.workspace_id == workspace_id
            ).all()
            
            panels = [self._mapper.to_entity(record) for record in records]
            
            # 캐시 저장
            await self._cache_manager.set(cache_key, panels, ttl=300)
            
            return panels
    
    async def find_by_type(self, panel_type: PanelType) -> List[Panel]:
        """타입별 패널 조회"""
        specification = PanelTypeSpecification(panel_type)
        return await self.find_all(specification)

# Plugin Repository 구현
class PluginRepository(BaseRepository[Plugin, PluginId]):
    """플러그인 리포지토리 구현"""
    
    def __init__(self,
                 db_context: IDbContext,
                 mapper: IPluginMapper,
                 file_storage: IFileStorage):
        super().__init__(db_context, mapper)
        self._file_storage = file_storage
    
    def _get_table_class(self) -> Type:
        return PluginTable
    
    async def save_with_package(self,
                               plugin: Plugin,
                               package_data: bytes) -> Plugin:
        """플러그인과 패키지 파일 함께 저장"""
        # 플러그인 메타데이터 저장
        saved_plugin = await self.save(plugin)
        
        # 패키지 파일 저장
        package_path = f"plugins/{plugin.id}/package.zip"
        await self._file_storage.save(package_path, package_data)
        
        return saved_plugin
    
    async def find_active_plugins(self) -> List[Plugin]:
        """활성 플러그인 조회"""
        specification = PluginStateSpecification(PluginState.ACTIVE)
        return await self.find_all(specification)
```

#### 2.4.2 External Service 통합
```python
# External Service 인터페이스
class IExternalService(ABC):
    """외부 서비스 기본 인터페이스"""
    
    @abstractmethod
    async def connect(self) -> None:
        """서비스 연결"""
        pass
    
    @abstractmethod
    async def disconnect(self) -> None:
        """서비스 연결 해제"""
        pass
    
    @abstractmethod
    async def health_check(self) -> ServiceHealth:
        """서비스 상태 확인"""
        pass

# File Storage Service
class FileStorageService(IExternalService):
    """파일 스토리지 서비스"""
    
    def __init__(self, config: FileStorageConfig):
        self._config = config
        self._client: Optional[StorageClient] = None
    
    async def connect(self) -> None:
        """스토리지 연결"""
        if self._config.provider == StorageProvider.S3:
            self._client = S3Client(
                access_key=self._config.access_key,
                secret_key=self._config.secret_key,
                region=self._config.region
            )
        elif self._config.provider == StorageProvider.LOCAL:
            self._client = LocalStorageClient(
                base_path=self._config.base_path
            )
        
        await self._client.connect()
    
    async def save_file(self,
                       path: str,
                       content: bytes,
                       metadata: Optional[Dict[str, str]] = None) -> FileInfo:
        """파일 저장"""
        if not self._client:
            raise ServiceNotConnectedError("File storage not connected")
        
        # 파일 검증
        self._validate_file(path, content)
        
        # 메타데이터 추가
        if metadata is None:
            metadata = {}
        metadata['uploaded_at'] = datetime.utcnow().isoformat()
        metadata['size'] = str(len(content))
        
        # 저장
        result = await self._client.put_object(
            key=path,
            body=content,
            metadata=metadata
        )
        
        return FileInfo(
            path=path,
            size=len(content),
            etag=result.etag,
            metadata=metadata
        )
    
    async def get_file(self, path: str) -> bytes:
        """파일 조회"""
        if not self._client:
            raise ServiceNotConnectedError("File storage not connected")
        
        try:
            response = await self._client.get_object(key=path)
            return response.body
        except ObjectNotFoundError:
            raise FileNotFoundError(f"File not found: {path}")

# Cache Service
class CacheService(IExternalService):
    """캐시 서비스"""
    
    def __init__(self, config: CacheConfig):
        self._config = config
        self._client: Optional[CacheClient] = None
        self._serializer = JsonSerializer()
    
    async def connect(self) -> None:
        """캐시 서버 연결"""
        if self._config.provider == CacheProvider.REDIS:
            self._client = RedisClient(
                host=self._config.host,
                port=self._config.port,
                password=self._config.password,
                db=self._config.database
            )
        elif self._config.provider == CacheProvider.MEMORY:
            self._client = MemoryCacheClient(
                max_size=self._config.max_size
            )
        
        await self._client.connect()
    
    async def get(self, key: str) -> Optional[Any]:
        """캐시 조회"""
        if not self._client:
            return None
        
        try:
            data = await self._client.get(key)
            if data:
                return self._serializer.deserialize(data)
            return None
        except Exception as e:
            logger.warning(f"Cache get error: {e}")
            return None
    
    async def set(self,
                 key: str,
                 value: Any,
                 ttl: Optional[int] = None) -> bool:
        """캐시 저장"""
        if not self._client:
            return False
        
        try:
            data = self._serializer.serialize(value)
            return await self._client.set(key, data, ttl=ttl)
        except Exception as e:
            logger.warning(f"Cache set error: {e}")
            return False
    
    async def invalidate(self, pattern: str) -> int:
        """패턴에 맞는 캐시 무효화"""
        if not self._client:
            return 0
        
        keys = await self._client.scan(pattern)
        if keys:
            return await self._client.delete(*keys)
        return 0

# Message Queue Service
class MessageQueueService(IExternalService):
    """메시지 큐 서비스"""
    
    def __init__(self, config: MessageQueueConfig):
        self._config = config
        self._client: Optional[QueueClient] = None
        self._consumers: Dict[str, QueueConsumer] = {}
    
    async def connect(self) -> None:
        """메시지 큐 연결"""
        if self._config.provider == QueueProvider.RABBITMQ:
            self._client = RabbitMQClient(
                host=self._config.host,
                port=self._config.port,
                username=self._config.username,
                password=self._config.password
            )
        elif self._config.provider == QueueProvider.KAFKA:
            self._client = KafkaClient(
                brokers=self._config.brokers,
                security_protocol=self._config.security_protocol
            )
        
        await self._client.connect()
    
    async def publish(self,
                     topic: str,
                     message: Message,
                     headers: Optional[Dict[str, str]] = None) -> bool:
        """메시지 발행"""
        if not self._client:
            raise ServiceNotConnectedError("Message queue not connected")
        
        try:
            return await self._client.publish(
                topic=topic,
                message=message.to_bytes(),
                headers=headers
            )
        except Exception as e:
            logger.error(f"Failed to publish message: {e}")
            return False
    
    async def subscribe(self,
                       topic: str,
                       handler: MessageHandler,
                       group_id: Optional[str] = None) -> str:
        """메시지 구독"""
        if not self._client:
            raise ServiceNotConnectedError("Message queue not connected")
        
        consumer = await self._client.create_consumer(
            topic=topic,
            group_id=group_id
        )
        
        consumer_id = str(uuid.uuid4())
        self._consumers[consumer_id] = consumer
        
        # 비동기 메시지 처리
        asyncio.create_task(
            self._consume_messages(consumer, handler)
        )
        
        return consumer_id
```

---

## 3. 시퀀스 다이어그램

### 3.1 플러그인 로딩 시퀀스

```mermaid
sequenceDiagram
    participant User
    participant UI as Plugin Manager UI
    participant PM as Plugin Manager
    participant PL as Plugin Loader
    participant PS as Plugin Sandbox
    participant PR as Plugin Repository
    participant FS as File System
    participant EB as Event Bus

    User->>UI: Select plugin to load
    UI->>PM: loadPlugin(pluginId)
    
    PM->>PR: findById(pluginId)
    PR-->>PM: Plugin metadata
    
    PM->>PM: Check dependencies
    PM->>PM: Check conflicts
    
    alt Dependencies not satisfied
        PM-->>UI: Error: Missing dependencies
    else All checks passed
        PM->>FS: Load plugin package
        FS-->>PM: Plugin files
        
        PM->>PL: createPluginInstance(files)
        PL->>PS: Create sandbox environment
        PS-->>PL: Sandbox ready
        
        PL->>PL: Load plugin module
        PL->>PL: Verify plugin interface
        
        PL->>PS: Initialize plugin in sandbox
        PS->>Plugin: initialize(context)
        Plugin-->>PS: Initialization complete
        
        PS-->>PL: Plugin initialized
        PL-->>PM: Plugin instance
        
        PM->>PR: updateState(LOADED)
        PR-->>PM: Updated
        
        PM->>EB: publish(PluginLoadedEvent)
        EB-->>Subscribers: Notify
        
        PM-->>UI: Plugin loaded successfully
        UI-->>User: Show success message
    end
```

### 3.2 명령 실행 시퀀스

```mermaid
sequenceDiagram
    participant User
    participant View
    participant Presenter
    participant CB as Command Bus
    participant CH as Command Handler
    participant DS as Domain Service
    participant Repo as Repository
    participant DB as Database
    participant EB as Event Bus

    User->>View: Click "Create Panel"
    View->>Presenter: onCreatePanelClicked()
    
    Presenter->>Presenter: Validate input
    Presenter->>CB: dispatch(CreatePanelCommand)
    
    CB->>CB: Find handler
    CB->>CH: handle(command)
    
    CH->>DS: validatePanelCreation()
    DS-->>CH: Validation result
    
    alt Validation failed
        CH-->>CB: Throw ValidationException
        CB-->>Presenter: Error result
        Presenter-->>View: Show error
    else Validation passed
        CH->>Repo: save(panel)
        
        Repo->>DB: BEGIN TRANSACTION
        Repo->>DB: INSERT panel
        DB-->>Repo: Success
        
        Repo->>EB: publish(PanelCreatedEvent)
        EB-->>Subscribers: Notify async
        
        Repo->>DB: COMMIT
        DB-->>Repo: Committed
        
        Repo-->>CH: Saved panel
        CH-->>CB: Success result
        CB-->>Presenter: Panel created
        
        Presenter->>View: updateUI(panel)
        View-->>User: Show new panel
    end
```

### 3.3 데이터 조회 시퀀스

```mermaid
sequenceDiagram
    participant User
    participant View
    participant Presenter
    participant QB as Query Bus
    participant QH as Query Handler
    participant Cache
    participant Repo as Repository
    participant DB as Database
    participant Mapper

    User->>View: Open workspace
    View->>Presenter: onWorkspaceOpened(workspaceId)
    
    Presenter->>QB: dispatch(GetWorkspacePanelsQuery)
    
    QB->>QH: handle(query)
    
    QH->>Cache: get("workspace:{id}:panels")
    
    alt Cache hit
        Cache-->>QH: Cached panels
        QH-->>QB: Return cached data
    else Cache miss
        Cache-->>QH: null
        
        QH->>Repo: findPanelsByWorkspace(workspaceId)
        
        Repo->>DB: SELECT * FROM panels WHERE workspace_id = ?
        DB-->>Repo: Panel records
        
        Repo->>Mapper: toEntities(records)
        Mapper-->>Repo: Panel entities
        
        Repo-->>QH: List<Panel>
        
        QH->>Cache: set("workspace:{id}:panels", panels, ttl=300)
        Cache-->>QH: Cached
        
        QH-->>QB: Return panels
    end
    
    QB-->>Presenter: Panel list
    
    Presenter->>Presenter: Transform to ViewModels
    Presenter->>View: updatePanels(viewModels)
    
    View->>View: Render panels
    View-->>User: Display workspace
```

---

## 4. 클래스 다이어그램

### 4.1 Core 클래스 구조

```mermaid
classDiagram
    %% Entity Base Classes
    class Entity {
        <<abstract>>
        -id: EntityId
        -version: int
        -events: List~DomainEvent~
        -createdAt: datetime
        -updatedAt: datetime
        +getId() EntityId
        +getVersion() int
        +addDomainEvent(event: DomainEvent) void
        +clearEvents() List~DomainEvent~
        +incrementVersion() void
    }

    class ValueObject {
        <<abstract>>
        +validate() void
        +equals(other: ValueObject) bool
        +hashCode() int
    }

    %% Domain Entities
    class Panel {
        -type: PanelType
        -title: string
        -position: Position
        -size: Size
        -state: PanelState
        -content: PanelContent
        -metadata: Dict
        +create(type, title, position) Panel
        +updateTitle(title: string) void
        +moveTo(position: Position) void
        +resize(size: Size) void
        +minimize() void
        +maximize() void
        +restore() void
    }

    class Workspace {
        -name: string
        -panels: List~Panel~
        -layout: LayoutConfig
        -settings: WorkspaceSettings
        +addPanel(panel: Panel) void
        +removePanel(panelId: PanelId) void
        +arrangeLayout(strategy: LayoutStrategy) void
        +saveState() WorkspaceState
        +loadState(state: WorkspaceState) void
    }

    class Plugin {
        -name: string
        -version: PluginVersion
        -metadata: PluginMetadata
        -state: PluginState
        -dependencies: List~PluginDependency~
        -permissions: Set~Permission~
        +canLoad(loadedPlugins: List~Plugin~) bool
        +load() void
        +activate() void
        +deactivate() void
        +unload() void
    }

    %% Value Objects
    class PanelId {
        -value: string
        +generate() PanelId
        +toString() string
    }

    class Position {
        -x: int
        -y: int
        -z: int
        +translate(dx, dy, dz) Position
        +distanceTo(other: Position) float
        +toDict() Dict
    }

    class Size {
        -width: int
        -height: int
        +scale(factor: float) Size
        +isValidForType(type: PanelType) bool
        +defaultForType(type: PanelType) Size
    }

    %% Domain Services
    class PanelLayoutService {
        -layoutRules: LayoutRules
        +validateLayout(panels: List~Panel~) LayoutValidationResult
        +calculateOptimalLayout(panels, containerSize) Dict
        +resolveOverlaps(panels: List~Panel~) List~Panel~
    }

    class PluginCompatibilityService {
        +checkCompatibility(plugin, existingPlugins) CompatibilityResult
        +resolveDependencies(plugin, availablePlugins) DependencyResolution
        +detectConflicts(plugin1, plugin2) List~Conflict~
    }

    %% Relationships
    Entity <|-- Panel
    Entity <|-- Workspace
    Entity <|-- Plugin
    
    ValueObject <|-- PanelId
    ValueObject <|-- Position
    ValueObject <|-- Size
    
    Panel "1" --> "1" PanelId
    Panel "1" --> "1" Position
    Panel "1" --> "1" Size
    
    Workspace "1" --> "*" Panel
    Plugin "1" --> "*" PluginDependency
    
    PanelLayoutService ..> Panel
    PluginCompatibilityService ..> Plugin
```

### 4.2 Plugin 클래스 구조

```mermaid
classDiagram
    %% Plugin Interfaces
    class IPlugin {
        <<interface>>
        +initialize(context: PluginContext) void
        +activate() void
        +deactivate() void
        +cleanup() void
        +getMetadata() PluginMetadata
    }

    class IPluginHost {
        <<interface>>
        +loadPlugin(pluginId: string) Plugin
        +unloadPlugin(pluginId: string) void
        +getLoadedPlugins() List~Plugin~
        +sendMessage(pluginId: string, message: Message) void
    }

    %% Plugin Runtime Classes
    class PluginManager {
        -registry: PluginRegistry
        -loader: PluginLoader
        -sandbox: PluginSandbox
        -eventBus: EventBus
        +discoverPlugins(directory: Path) List~PluginMetadata~
        +installPlugin(package: PluginPackage) PluginId
        +loadPlugin(pluginId: PluginId) void
        +unloadPlugin(pluginId: PluginId) void
        +getPluginStatus(pluginId: PluginId) PluginStatus
    }

    class PluginLoader {
        -moduleLoader: ModuleLoader
        -validator: PluginValidator
        +loadPluginModule(path: Path) Module
        +createPluginInstance(module: Module) IPlugin
        +validatePlugin(plugin: IPlugin) ValidationResult
    }

    class PluginSandbox {
        -containers: Dict~PluginId, Container~
        -resourceMonitor: ResourceMonitor
        +createContainer(pluginId: PluginId) Container
        +executeInSandbox(pluginId, func: Callable) Any
        +setResourceLimits(pluginId, limits: ResourceLimits) void
        +getResourceUsage(pluginId) ResourceUsage
    }

    class PluginContext {
        -serviceLocator: IServiceLocator
        -eventBus: IEventBus
        -permissionManager: IPermissionManager
        -logger: ILogger
        +getService(serviceType: type) Any
        +emitEvent(event: Event) void
        +checkPermission(permission: string) bool
        +log(level: LogLevel, message: string) void
    }

    %% Plugin Implementation Example
    class TextEditorPlugin {
        -view: TextEditorView
        -presenter: TextEditorPresenter
        -model: TextEditorModel
        +initialize(context: PluginContext) void
        +createPanel() Panel
        +handleCommand(command: Command) void
    }

    %% Relationships
    IPlugin <|.. TextEditorPlugin
    
    PluginManager "1" --> "1" PluginLoader
    PluginManager "1" --> "1" PluginSandbox
    PluginManager "1" --> "*" IPlugin
    
    PluginLoader ..> IPlugin : creates
    PluginSandbox "1" --> "*" Container
    
    IPlugin ..> PluginContext : uses
    PluginContext "1" --> "1" IServiceLocator
    PluginContext "1" --> "1" IEventBus
    
    TextEditorPlugin --> TextEditorView
    TextEditorPlugin --> TextEditorPresenter
    TextEditorPlugin --> TextEditorModel
```

### 4.3 Data Access 클래스 구조

```mermaid
classDiagram
    %% Repository Interfaces
    class IRepository~T, TId~ {
        <<interface>>
        +findById(id: TId) T
        +findAll(spec: ISpecification) List~T~
        +save(entity: T) T
        +delete(id: TId) bool
    }

    class IUnitOfWork {
        <<interface>>
        +beginTransaction() void
        +commit() void
        +rollback() void
        +getRepository(type: type) IRepository
    }

    %% Repository Implementations
    class BaseRepository~T, TId~ {
        <<abstract>>
        #dbContext: IDbContext
        #mapper: IEntityMapper
        #cache: Dict
        +findById(id: TId) T
        +findAll(spec: ISpecification) List~T~
        +save(entity: T) T
        +delete(id: TId) bool
        #publishEvents(entity: T) void
    }

    class PanelRepository {
        -cacheManager: ICacheManager
        +findByWorkspace(workspaceId: string) List~Panel~
        +findByType(type: PanelType) List~Panel~
        +findActive() List~Panel~
    }

    class PluginRepository {
        -fileStorage: IFileStorage
        +saveWithPackage(plugin, packageData) Plugin
        +findActivePlugins() List~Plugin~
        +findByDependency(dependency: string) List~Plugin~
    }

    %% Data Context
    class DbContext {
        -connection: IDbConnection
        -transactionManager: TransactionManager
        -eventPublisher: IEventPublisher
        +session() Session
        +executeQuery(query: string, params: Dict) Result
        +executeBatch(queries: List) void
    }

    %% Mappers
    class IEntityMapper~TEntity, TRecord~ {
        <<interface>>
        +toEntity(record: TRecord) TEntity
        +toRecord(entity: TEntity) TRecord
    }

    class PanelMapper {
        +toEntity(record: PanelRecord) Panel
        +toRecord(entity: Panel) PanelRecord
        -mapPosition(data: Dict) Position
        -mapSize(data: Dict) Size
    }

    %% Specifications
    class ISpecification~T~ {
        <<interface>>
        +isSatisfiedBy(entity: T) bool
        +toExpression() Expression
        +and(other: ISpecification) ISpecification
        +or(other: ISpecification) ISpecification
    }

    class CompositeSpecification~T~ {
        <<abstract>>
        +and(other: ISpecification) ISpecification
        +or(other: ISpecification) ISpecification
        +not() ISpecification
    }

    class PanelTypeSpecification {
        -panelType: PanelType
        +isSatisfiedBy(panel: Panel) bool
        +toExpression() Expression
    }

    %% Relationships
    IRepository <|.. BaseRepository
    BaseRepository <|-- PanelRepository
    BaseRepository <|-- PluginRepository
    
    BaseRepository --> IDbContext
    BaseRepository --> IEntityMapper
    
    IEntityMapper <|.. PanelMapper
    
    PanelRepository ..> Panel
    PluginRepository ..> Plugin
    
    ISpecification <|-- CompositeSpecification
    CompositeSpecification <|-- PanelTypeSpecification
    
    DbContext --> TransactionManager
    DbContext --> IEventPublisher
    
    IUnitOfWork <|.. DbContext
```

---

이 시스템 아키텍처 설계서는 Clean Architecture 원칙을 철저히 따르며, 각 계층의 책임과 경계를 명확히 정의합니다. 의존성은 항상 안쪽으로만 향하며, 비즈니스 로직은 외부 프레임워크나 UI로부터 완전히 독립적입니다. 

플러그인 시스템은 동적 확장성을 제공하면서도 안전한 샌드박스 환경에서 실행되며, 각 컴포넌트는 느슨하게 결합되어 있어 유지보수와 테스트가 용이합니다. 

이벤트 기반 아키텍처와 CQRS 패턴을 통해 확장성과 성능을 보장하며, 리포지토리 패턴과 명세 패턴을 통해 데이터 접근 계층의 유연성을 확보했습니다.