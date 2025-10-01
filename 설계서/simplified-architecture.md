# System Architecture Design (Simplified)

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
│  │  └─────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────┐   │
└─────────────────────────────────────────────────────────┘
        ← Dependencies point inward only →
```

#### 1.1.2 핵심 원칙 구현
```python
# 의존성 역전 원칙 (DIP) 구현 예시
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
```

#### 1.1.3 경계 보호 (Boundary Protection)
- 계층 간 경계는 인터페이스로 정의
- DTO를 통한 데이터 전달로 계층 간 결합도 최소화
- 각 계층은 자체 모델을 가지며 매핑을 통해 변환

### 1.2 계층 구조

#### 1.2.1 계층별 책임과 구성
```yaml
Presentation Layer:
  책임:
    - UI 렌더링 및 사용자 상호작용
    - 입력 검증 (형식적)
    - 프레젠테이션 로직
  구성요소:
    - Views (MainWindow, PanelView, DialogView)
    - Presenters (MainPresenter, PanelPresenter, PluginPresenter)
    - ViewModels (WorkspaceViewModel, PanelViewModel, SettingsViewModel)

Application Layer:
  책임:
    - Use Case 조정
    - 트랜잭션 경계 관리
    - 보안 검증
  구성요소:
    - Use Cases (CreatePanelUseCase, LoadPluginUseCase, SaveWorkspaceUseCase)
    - Services (AuthenticationService, NotificationService, EventDispatcher)
    - DTOs (Request/Response, Command/Query 객체)

Domain Layer:
  책임:
    - 핵심 비즈니스 규칙
    - 엔티티 무결성 보장
    - 도메인 이벤트 발생
  구성요소:
    - Entities (Panel, Plugin, Workspace)
    - Value Objects (PanelId, PluginVersion, Position)
    - Domain Services (PanelLayoutService, PluginCompatibilityService)

Infrastructure Layer:
  책임:
    - 외부 시스템 통합
    - 데이터 영속성
    - 기술적 서비스 제공
  구성요소:
    - Repositories (PanelRepository, PluginRepository, WorkspaceRepository)
    - External Services (FileSystemService, DatabaseService, CacheService)
```

#### 1.2.2 계층 간 통신 규칙
- 상위 계층은 하위 계층의 인터페이스를 통해서만 통신
- 하위 계층은 상위 계층을 알지 못함
- 이벤트 기반 통신으로 계층 간 느슨한 결합 유지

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
    
    async def publish(self, event: Event) -> None:
        """이벤트 발행"""
        for middleware in self._middleware:
            event = await middleware(event)
        
        handlers = self._handlers.get(type(event), [])
        await asyncio.gather(*[handler(event) for handler in handlers])
```

#### 1.3.3 CQRS 패턴 구현
- Command와 Query를 분리하여 읽기/쓰기 최적화
- Command Handler는 상태 변경 처리
- Query Handler는 데이터 조회 최적화
- 각각 독립적인 모델과 저장소 사용 가능

---

## 2. 컴포넌트 설계

### 2.1 Presentation Layer

#### 2.1.1 View 컴포넌트 아키텍처
- **MVP (Model-View-Presenter) 패턴** 적용
- View는 순수한 UI 로직만 포함
- Presenter가 비즈니스 로직과 View 연결
- ViewModel을 통한 데이터 바인딩

#### 2.1.2 Widget 계층 구조
```python
# Widget 계층 구조
BaseWidget (추상 클래스)
├── CompositeWidget (복합 위젯)
│   ├── DockableWidget (도킹 가능)
│   └── TabWidget (탭 위젯)
└── SimpleWidget (단순 위젯)
    ├── ButtonWidget
    └── TextWidget
```

#### 2.1.3 이벤트 처리 메커니즘
- 중앙 집중식 EventProcessor
- 이벤트 필터링 및 변환 지원
- 비동기 이벤트 처리
- UI 이벤트를 도메인 이벤트로 매핑

### 2.2 Application Layer

#### 2.2.1 Controller 설계
- ApplicationController: 전체 애플리케이션 흐름 제어
- 도메인별 Controller (PanelController, PluginController 등)
- Use Case Factory를 통한 동적 생성
- 트랜잭션 범위 관리

#### 2.2.2 Service 계층
> 📌 **참조**: 구체적인 서비스 인터페이스는 `domain-models-interfaces.md`의 섹션 4 참조

- 애플리케이션 서비스는 Use Case 조정 담당
- 도메인 서비스와 명확히 구분
- 횡단 관심사(인증, 로깅 등) 처리

#### 2.2.3 Command/Query 분리
> 📌 **참조**: Command/Query 모델 정의는 `domain-models-interfaces.md`의 섹션 9 참조

- CommandBus와 QueryBus 분리 운영
- 미들웨어 체인 지원
- 캐싱 전략 적용 가능

### 2.3 Domain Layer

> 📌 **참조**: 도메인 엔티티, 값 객체, 도메인 서비스의 상세 정의는 `domain-models-interfaces.md`의 섹션 1-3 참조

#### 핵심 설계 원칙
- 풍부한 도메인 모델(Rich Domain Model)
- 엔티티 내부에 비즈니스 로직 캡슐화
- 값 객체를 통한 타입 안정성
- 도메인 이벤트 발생으로 부수효과 처리

### 2.4 Infrastructure Layer

#### 2.4.1 Repository 패턴
> 📌 **참조**: Repository 인터페이스는 `domain-models-interfaces.md`의 섹션 5.1 참조

```python
# Repository 구현 전략
class BaseRepository(IRepository[TEntity, TId]):
    """리포지토리 기본 구현"""
    
    def __init__(self, db_context: IDbContext, mapper: IEntityMapper):
        self._db_context = db_context
        self._mapper = mapper
        self._cache: Dict[TId, TEntity] = {}
    
    async def save(self, entity: TEntity) -> TEntity:
        # 1. DB 레코드로 변환
        record = self._mapper.to_record(entity)
        # 2. 영속화
        await self._db_context.save(record)
        # 3. 도메인 이벤트 발행
        await self._publish_events(entity)
        return entity
```

#### 2.4.2 External Service 통합
> 📌 **참조**: 외부 서비스 인터페이스는 `domain-models-interfaces.md`의 섹션 5.3 참조

- Adapter 패턴을 통한 외부 시스템 통합
- Circuit Breaker 패턴으로 장애 격리
- Retry 정책 적용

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
        
        Repo-->>QH: List<Panel>
        
        QH->>Cache: set("workspace:{id}:panels", panels, ttl=300)
        Cache-->>QH: Cached
        
        QH-->>QB: Return panels
    end
    
    QB-->>Presenter: Panel list
    Presenter->>View: updatePanels(viewModels)
    View-->>User: Display workspace
```

---

## 4. 클래스 다이어그램

### 4.1 아키텍처 레이어 관계

```mermaid
classDiagram
    %% Layer Boundaries
    class PresentationLayer {
        <<layer>>
        +Views
        +Presenters
        +ViewModels
    }

    class ApplicationLayer {
        <<layer>>
        +UseCases
        +Services
        +DTOs
    }

    class DomainLayer {
        <<layer>>
        +Entities
        +ValueObjects
        +DomainServices
        +DomainEvents
    }

    class InfrastructureLayer {
        <<layer>>
        +Repositories
        +ExternalServices
        +Mappers
    }

    %% Dependencies (pointing inward)
    PresentationLayer --> ApplicationLayer : uses
    ApplicationLayer --> DomainLayer : uses
    InfrastructureLayer --> DomainLayer : implements
    InfrastructureLayer --> ApplicationLayer : implements
```

### 4.2 핵심 컴포넌트 관계

```mermaid
classDiagram
    %% Core Components
    class Controller {
        -commandBus: ICommandBus
        -queryBus: IQueryBus
        +executeUseCase(name, request)
    }

    class UseCase {
        <<interface>>
        +execute(request) Response
    }

    class Repository {
        <<interface>>
        +findById(id) Entity
        +save(entity) Entity
    }

    class DomainService {
        <<interface>>
        +executeBusinessRule()
    }

    class Entity {
        <<abstract>>
        -id: EntityId
        -events: List~DomainEvent~
        +addDomainEvent(event)
    }

    class EventBus {
        -handlers: Map
        +publish(event)
        +subscribe(type, handler)
    }

    %% Relationships
    Controller --> UseCase : orchestrates
    UseCase --> Repository : uses
    UseCase --> DomainService : uses
    Repository ..> Entity : manages
    Entity --> EventBus : publishes events
```

---

## 요약

이 시스템 아키텍처는 Clean Architecture 원칙을 철저히 따르며:

1. **의존성 규칙**: 모든 의존성은 안쪽(도메인)으로만 향함
2. **계층 분리**: 각 계층은 명확한 책임과 경계를 가짐
3. **테스트 가능성**: 인터페이스 기반 설계로 모의 객체 사용 용이
4. **확장성**: 플러그인 시스템과 이벤트 기반 아키텍처
5. **유지보수성**: SOLID 원칙 준수와 명확한 구조

> 📌 **참고 문서**: 
> - 도메인 모델 상세: `domain-models-interfaces.md`
> - 구현 가이드: 별도 구현 문서 참조