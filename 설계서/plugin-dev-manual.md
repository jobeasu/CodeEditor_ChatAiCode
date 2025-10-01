# 🚀 확장 가능한 통합 개발 환경 - 플러그인 개발 매뉴얼 v4.0

## 📋 목차
1. [Clean Architecture 아키텍처 개요](#1-clean-architecture-아키텍처-개요)
2. [플러그인 개발 시작하기](#2-플러그인-개발-시작하기)
3. [Domain Layer 구현](#3-domain-layer-구현)
4. [Application Layer - CQRS 패턴](#4-application-layer---cqrs-패턴)
5. [Infrastructure Layer - Repository 패턴](#5-infrastructure-layer---repository-패턴)
6. [Presentation Layer - MVP 패턴](#6-presentation-layer---mvp-패턴)
7. [이벤트 기반 아키텍처](#7-이벤트-기반-아키텍처)
8. [플러그인 샌드박스 및 보안](#8-플러그인-샌드박스-및-보안)
9. [테스트 전략](#9-테스트-전략)
10. [배포 및 버전 관리](#10-배포-및-버전-관리)

---

## 1. Clean Architecture 아키텍처 개요

### 1.1 의존성 규칙 (Dependency Rule)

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

### 1.2 핵심 원칙 구현

```python
# 의존성 역전 원칙 (DIP) 구현 예제
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable, Optional, List, TypeVar, Generic

TEntity = TypeVar('TEntity', bound='Entity')
TId = TypeVar('TId')

@runtime_checkable
class IRepository(Protocol, Generic[TEntity, TId]):
    """도메인 계층에서 정의하는 리포지토리 인터페이스"""
    async def find_by_id(self, id: TId) -> Optional[TEntity]:
        ...
    
    async def find_all(self, specification: 'ISpecification') -> List[TEntity]:
        ...
    
    async def save(self, entity: TEntity) -> TEntity:
        ...
    
    async def delete(self, id: TId) -> bool:
        ...

class DomainService:
    """도메인 서비스는 추상화에만 의존"""
    def __init__(self, repository: IRepository):
        self._repository = repository  # 인터페이스에만 의존
    
    async def execute_business_logic(self, entity_id: str) -> 'Result':
        entity = await self._repository.find_by_id(entity_id)
        # 비즈니스 로직 수행
        return Result(entity)
```

### 1.3 경계 보호 (Boundary Protection)

```python
from dataclasses import dataclass
from abc import ABC, abstractmethod

class IBoundary(ABC):
    """계층 간 경계를 정의하는 인터페이스"""
    
    @abstractmethod
    async def execute(self, request: 'Request') -> 'Response':
        """경계를 통과하는 유일한 메서드"""
        pass

@dataclass(frozen=True)
class CreatePanelRequest:
    """Presentation → Application 경계 DTO"""
    panel_type: str
    title: str
    position: dict
    size: Optional[dict] = None
    
    def to_command(self) -> 'CreatePanelCommand':
        """Application 계층의 Command로 변환"""
        return CreatePanelCommand(
            panel_type=PanelType(self.panel_type),
            title=self.title,
            position=Position(**self.position),
            size=Size(**self.size) if self.size else None
        )
```

---

## 2. 플러그인 개발 시작하기

### 2.1 플러그인 구조 (Clean Architecture 준수)

```
my-plugin/
├── manifest.yaml                    # 플러그인 매니페스트
├── plugin.py                       # 진입점
├── requirements.txt                # 의존성
├── src/
│   ├── domain/                    # Domain Layer
│   │   ├── entities/              # Panel, Workspace, Plugin 엔티티
│   │   ├── value_objects/         # Position, Size, PluginVersion 등
│   │   ├── events/                # 도메인 이벤트
│   │   ├── services/              # 도메인 서비스
│   │   └── interfaces/            # 도메인 인터페이스
│   ├── application/               # Application Layer
│   │   ├── commands/              # 명령
│   │   ├── queries/               # 쿼리
│   │   ├── handlers/              # 핸들러
│   │   ├── use_cases/             # 유스케이스
│   │   └── dto/                   # DTO
│   ├── infrastructure/            # Infrastructure Layer
│   │   ├── repositories/          # 리포지토리 구현
│   │   ├── adapters/              # 외부 서비스 어댑터
│   │   ├── persistence/           # 영속성
│   │   └── messaging/             # 메시징
│   └── presentation/              # Presentation Layer
│       ├── views/                 # 뷰
│       ├── presenters/            # 프레젠터
│       └── view_models/           # 뷰 모델
├── tests/
│   ├── unit/                      # 단위 테스트
│   ├── integration/               # 통합 테스트
│   └── e2e/                       # E2E 테스트
└── docs/                          # 문서
```

### 2.2 플러그인 매니페스트 v4.0

```yaml
plugin:
  id: "com.example.panel-manager"
  name: "Advanced Panel Manager"
  version: "4.0.0"
  description: "Clean Architecture based panel management plugin"
  author: "Your Name"
  license: "MIT"
  
api:
  minimum: "3.0.0"
  maximum: "4.0.0"

dependencies:
  required:
    - id: "com.example.core-services"
      version: ">=3.0.0"
  optional:
    - id: "com.example.themes"
      version: "^4.0.0"

permissions:
  required:
    - filesystem.read
    - filesystem.write
    - panel.create
    - panel.modify
  optional:
    - network.http
    - database.query

sandbox:
  isolation_level: "strict"
  resource_limits:
    cpu: "50%"
    memory: "512MB"
    disk: "1GB"
  
entry_points:
  main: "src.plugin:PanelManagerPlugin"
  
architecture:
  pattern: "clean-architecture"
  layers:
    domain:
      entities: ["Panel", "Workspace", "Plugin"]
      value_objects: ["Position", "Size", "PanelId", "WorkspaceId", "PluginVersion"]
      services: ["PanelLayoutService", "PluginCompatibilityService"]
    application:
      use_cases: ["CreatePanel", "MovePanel", "LoadPlugin"]
      commands: ["CreatePanelCommand", "MovePanelCommand"]
      queries: ["GetPanelByIdQuery", "GetActivePluginsQuery"]
    infrastructure:
      repositories: ["PanelRepository", "PluginRepository", "WorkspaceRepository"]
      adapters: ["FileSystemAdapter", "MessageQueueAdapter"]
    presentation:
      views: ["MainView", "PanelView"]
      presenters: ["MainPresenter", "PanelPresenter"]
```

---

## 3. Domain Layer 구현

### 3.1 엔티티 (Entity)

```python
# src/domain/entities/base.py
from abc import ABC
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Any
from uuid import uuid4

from ..value_objects import EntityId
from ..events import DomainEvent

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
```

```python
# src/domain/entities/panel.py
from enum import Enum
from typing import Optional, Dict, Any

from .base import Entity
from ..value_objects import PanelId, Position, Size
from ..events import PanelCreatedEvent, PanelMovedEvent, PanelResizedEvent

class PanelState(Enum):
    NORMAL = "normal"
    MINIMIZED = "minimized"
    MAXIMIZED = "maximized"
    FLOATING = "floating"
    DOCKED = "docked"

class PanelType(Enum):
    EDITOR = "editor"
    TERMINAL = "terminal"
    EXPLORER = "explorer"
    OUTPUT = "output"
    BROWSER = "browser"
    CUSTOM = "custom"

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
        self._content: Optional['PanelContent'] = None
        self._metadata: Dict[str, Any] = {}
        self._priority = 0
    
    @classmethod
    def create(cls,
              type: PanelType,
              title: str,
              position: Position,
              size: Optional[Size] = None) -> 'Panel':
        """패널 생성 팩토리 메서드"""
        panel_id = PanelId.generate()
        
        if size is None:
            size = Size.default_for_type(type)
        
        panel = cls(
            id=panel_id,
            type=type,
            title=title,
            position=position,
            size=size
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
    
    def move_to(self, new_position: Position) -> None:
        """패널 이동"""
        if self._position == new_position:
            return
        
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
        """패널 크기 변경"""
        if self._size == new_size:
            return
        
        if not new_size.is_valid_for_type(self._type):
            raise ValueError(f"Invalid size for panel type {self._type}")
        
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
        """패널 최소화"""
        self._state = PanelState.MINIMIZED
        self.increment_version()
    
    def maximize(self) -> None:
        """패널 최대화"""
        self._state = PanelState.MAXIMIZED
        self.increment_version()
    
    def restore(self) -> None:
        """패널 복원"""
        self._state = PanelState.NORMAL
        self.increment_version()
    
    @property
    def type(self) -> PanelType:
        return self._type
    
    @property
    def title(self) -> str:
        return self._title
    
    @property
    def position(self) -> Position:
        return self._position
    
    @property
    def size(self) -> Size:
        return self._size
    
    @property
    def state(self) -> PanelState:
        return self._state
```

### 3.2 값 객체 (Value Object)

```python
# src/domain/value_objects/base.py
from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass(frozen=True)
class ValueObject(ABC):
    """모든 Value Object의 기본 클래스"""
    
    def __post_init__(self):
        self.validate()
    
    @abstractmethod
    def validate(self) -> None:
        """유효성 검증"""
        pass
```

```python
# src/domain/value_objects/identifiers.py
from dataclasses import dataclass
from uuid import UUID, uuid4

from .base import ValueObject

@dataclass(frozen=True)
class EntityId(ValueObject):
    """엔티티 ID 기본 클래스"""
    value: str
    
    def validate(self) -> None:
        if not self.value:
            raise ValueError("Entity ID cannot be empty")
        try:
            UUID(self.value)
        except ValueError:
            raise ValueError("Entity ID must be a valid UUID")
    
    @classmethod
    def generate(cls) -> 'EntityId':
        """새 ID 생성"""
        return cls(str(uuid4()))
    
    def __str__(self) -> str:
        return self.value

@dataclass(frozen=True)
class PanelId(EntityId):
    """패널 ID"""
    
    @classmethod
    def generate(cls) -> 'PanelId':
        return cls(str(uuid4()))

@dataclass(frozen=True)
class WorkspaceId(EntityId):
    """워크스페이스 ID"""
    
    @classmethod
    def generate(cls) -> 'WorkspaceId':
        return cls(str(uuid4()))

@dataclass(frozen=True)
class PluginId(EntityId):
    """플러그인 ID"""
    
    @classmethod
    def generate(cls) -> 'PluginId':
        return cls(str(uuid4()))
```

```python
# src/domain/value_objects/geometry.py
from dataclasses import dataclass
from typing import Dict
import math

from .base import ValueObject
from ..entities.panel import PanelType

@dataclass(frozen=True)
class Position(ValueObject):
    """위치 정보"""
    x: int
    y: int
    z: int = 0
    
    def validate(self) -> None:
        if self.x < 0 or self.y < 0 or self.z < 0:
            raise ValueError("Position values must be non-negative")
    
    def translate(self, dx: int, dy: int, dz: int = 0) -> 'Position':
        """위치 이동"""
        return Position(
            self.x + dx,
            self.y + dy,
            self.z + dz
        )
    
    def distance_to(self, other: 'Position') -> float:
        """다른 위치까지의 거리"""
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            (self.z - other.z) ** 2
        )
    
    def to_dict(self) -> Dict[str, int]:
        return {"x": self.x, "y": self.y, "z": self.z}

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
        if self.width < self.MIN_WIDTH or self.width > self.MAX_WIDTH:
            raise ValueError(f"Width must be between {self.MIN_WIDTH} and {self.MAX_WIDTH}")
        if self.height < self.MIN_HEIGHT or self.height > self.MAX_HEIGHT:
            raise ValueError(f"Height must be between {self.MIN_HEIGHT} and {self.MAX_HEIGHT}")
    
    def is_valid_for_type(self, panel_type: PanelType) -> bool:
        """패널 타입에 대한 유효성 확인"""
        # 패널 타입별 최소 크기 확인
        min_sizes = {
            PanelType.EDITOR: (400, 300),
            PanelType.TERMINAL: (300, 200),
            PanelType.EXPLORER: (200, 300),
            PanelType.OUTPUT: (300, 150),
            PanelType.BROWSER: (600, 400),
            PanelType.CUSTOM: (100, 100)
        }
        
        min_width, min_height = min_sizes.get(panel_type, (100, 100))
        return self.width >= min_width and self.height >= min_height
    
    def scale(self, factor: float) -> 'Size':
        """크기 조정"""
        return Size(
            width=int(self.width * factor),
            height=int(self.height * factor)
        )
    
    def to_dict(self) -> Dict[str, int]:
        return {"width": self.width, "height": self.height}
    
    @classmethod
    def default_for_type(cls, panel_type: PanelType) -> 'Size':
        """패널 타입별 기본 크기"""
        defaults = {
            PanelType.EDITOR: cls(800, 600),
            PanelType.TERMINAL: cls(800, 300),
            PanelType.EXPLORER: cls(300, 600),
            PanelType.OUTPUT: cls(800, 200),
            PanelType.BROWSER: cls(1024, 768),
            PanelType.CUSTOM: cls(400, 400)
        }
        return defaults.get(panel_type, cls(400, 400))

@dataclass(frozen=True)
class Rectangle(ValueObject):
    """사각형 영역"""
    position: Position
    size: Size
    
    def validate(self) -> None:
        # Position과 Size의 validate는 자동으로 호출됨
        pass
    
    def intersects(self, other: 'Rectangle') -> bool:
        """다른 사각형과 교차 여부"""
        return not (
            self.position.x + self.size.width <= other.position.x or
            other.position.x + other.size.width <= self.position.x or
            self.position.y + self.size.height <= other.position.y or
            other.position.y + other.size.height <= self.position.y
        )
    
    def contains_point(self, point: Position) -> bool:
        """점 포함 여부"""
        return (
            self.position.x <= point.x <= self.position.x + self.size.width and
            self.position.y <= point.y <= self.position.y + self.size.height
        )
    
    def area(self) -> int:
        """면적"""
        return self.size.width * self.size.height
```

### 3.3 도메인 서비스

```python
# src/domain/services/panel_layout_service.py
from typing import List, Dict
from enum import Enum

from ..entities import Panel
from ..value_objects import PanelId, Position, Size, Rectangle

class LayoutStrategy(Enum):
    GRID = "grid"
    CASCADE = "cascade"
    TILE = "tile"
    FREE = "free"

class PanelLayoutService:
    """패널 레이아웃 도메인 서비스"""
    
    def __init__(self):
        self._grid_size = 10
    
    def validate_layout(self, panels: List[Panel]) -> bool:
        """레이아웃 유효성 검증"""
        # 패널 간 겹침 확인
        for i, panel1 in enumerate(panels):
            rect1 = Rectangle(panel1.position, panel1.size)
            for panel2 in panels[i+1:]:
                rect2 = Rectangle(panel2.position, panel2.size)
                if rect1.intersects(rect2):
                    return False
        return True
    
    def calculate_optimal_layout(self,
                               panels: List[Panel],
                               container_size: Size) -> Dict[PanelId, Position]:
        """최적 레이아웃 계산"""
        positions = {}
        
        if not panels:
            return positions
        
        # 그리드 기반 레이아웃
        cols = int(math.sqrt(len(panels)))
        rows = math.ceil(len(panels) / cols)
        
        panel_width = container_size.width // cols
        panel_height = container_size.height // rows
        
        for idx, panel in enumerate(panels):
            row = idx // cols
            col = idx % cols
            
            positions[panel.id] = Position(
                x=col * panel_width,
                y=row * panel_height
            )
        
        return positions
    
    def resolve_overlaps(self, panels: List[Panel]) -> List[Panel]:
        """겹침 해결"""
        resolved = []
        occupied_areas = []
        
        for panel in panels:
            rect = Rectangle(panel.position, panel.size)
            
            # 겹치는 영역 찾기
            while any(rect.intersects(area) for area in occupied_areas):
                # 오른쪽으로 이동
                new_position = panel.position.translate(self._grid_size, 0)
                panel.move_to(new_position)
                rect = Rectangle(new_position, panel.size)
            
            occupied_areas.append(rect)
            resolved.append(panel)
        
        return resolved
    
    def arrange_panels(self, panels: List[Panel], strategy: LayoutStrategy) -> Dict[PanelId, Position]:
        """패널 정렬"""
        if strategy == LayoutStrategy.GRID:
            return self._arrange_grid(panels)
        elif strategy == LayoutStrategy.CASCADE:
            return self._arrange_cascade(panels)
        elif strategy == LayoutStrategy.TILE:
            return self._arrange_tile(panels)
        else:  # FREE
            return {panel.id: panel.position for panel in panels}
    
    def _arrange_grid(self, panels: List[Panel]) -> Dict[PanelId, Position]:
        """그리드 정렬"""
        positions = {}
        grid_size = 100
        cols = 3
        
        for idx, panel in enumerate(panels):
            row = idx // cols
            col = idx % cols
            positions[panel.id] = Position(
                x=col * (panel.size.width + grid_size),
                y=row * (panel.size.height + grid_size)
            )
        
        return positions
    
    def _arrange_cascade(self, panels: List[Panel]) -> Dict[PanelId, Position]:
        """계단식 정렬"""
        positions = {}
        offset = 30
        
        for idx, panel in enumerate(panels):
            positions[panel.id] = Position(
                x=idx * offset,
                y=idx * offset
            )
        
        return positions
    
    def _arrange_tile(self, panels: List[Panel]) -> Dict[PanelId, Position]:
        """타일 정렬"""
        # 화면을 동일하게 분할
        positions = {}
        
        if not panels:
            return positions
        
        # 간단한 2x2 타일링
        for idx, panel in enumerate(panels[:4]):
            x = (idx % 2) * 512
            y = (idx // 2) * 384
            positions[panel.id] = Position(x=x, y=y)
        
        return positions
```

### 3.4 도메인 이벤트

```python
# src/domain/events/base.py
from dataclasses import dataclass, field
from datetime import datetime
from abc import ABC

@dataclass(frozen=True)
class Event(ABC):
    """이벤트 기본 클래스"""
    
    @property
    def type(self) -> str:
        return self.__class__.__name__

@dataclass(frozen=True)
class DomainEvent(Event):
    """도메인 이벤트 기본 클래스"""
    aggregate_id: str
    occurred_at: datetime = field(default_factory=datetime.utcnow)
    version: int = 1
```

```python
# src/domain/events/panel_events.py
from dataclasses import dataclass
from typing import Dict

from .base import DomainEvent

@dataclass(frozen=True)
class PanelCreatedEvent(DomainEvent):
    """패널 생성 이벤트"""
    panel_type: str
    title: str
    position: Dict[str, int]

@dataclass(frozen=True)
class PanelTitleChangedEvent(DomainEvent):
    """패널 제목 변경 이벤트"""
    old_title: str
    new_title: str

@dataclass(frozen=True)
class PanelMovedEvent(DomainEvent):
    """패널 이동 이벤트"""
    old_position: Dict[str, int]
    new_position: Dict[str, int]

@dataclass(frozen=True)
class PanelResizedEvent(DomainEvent):
    """패널 크기 변경 이벤트"""
    old_size: Dict[str, int]
    new_size: Dict[str, int]

@dataclass(frozen=True)
class PanelStateChangedEvent(DomainEvent):
    """패널 상태 변경 이벤트"""
    old_state: str
    new_state: str
```

---

## 4. Application Layer - CQRS 패턴

### 4.1 Command와 Command Handler

```python
# src/application/commands/base.py
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

TCommand = TypeVar('TCommand')

class ICommand(ABC):
    """명령 인터페이스"""
    pass

class ICommandHandler(ABC, Generic[TCommand]):
    """명령 핸들러 인터페이스"""
    
    @abstractmethod
    async def handle(self, command: TCommand) -> None:
        pass
```

```python
# src/application/commands/panel_commands.py
from dataclasses import dataclass
from typing import Optional

from .base import ICommand
from ...domain.entities.panel import PanelType
from ...domain.value_objects import Position, Size

@dataclass(frozen=True)
class CreatePanelCommand(ICommand):
    """패널 생성 명령"""
    panel_type: PanelType
    title: str
    position: Position
    size: Optional[Size] = None

@dataclass(frozen=True)
class UpdatePanelTitleCommand(ICommand):
    """패널 제목 업데이트 명령"""
    panel_id: str
    new_title: str
    updated_by: str

@dataclass(frozen=True)
class MovePanelCommand(ICommand):
    """패널 이동 명령"""
    panel_id: str
    new_position: Position

@dataclass(frozen=True)
class ResizePanelCommand(ICommand):
    """패널 크기 변경 명령"""
    panel_id: str
    new_size: Size
```

```python
# src/application/handlers/panel_command_handlers.py
from typing import Optional

from ...domain.entities import Panel
from ...domain.value_objects import PanelId
from ...domain.interfaces import IPanelRepository, IEventPublisher
from ..commands.panel_commands import (
    CreatePanelCommand,
    MovePanelCommand,
    ResizePanelCommand,
    ICommandHandler
)

class CreatePanelCommandHandler(ICommandHandler[CreatePanelCommand]):
    """패널 생성 명령 핸들러"""
    
    def __init__(self,
                 repository: IPanelRepository,
                 event_publisher: IEventPublisher):
        self._repository = repository
        self._event_publisher = event_publisher
    
    async def handle(self, command: CreatePanelCommand) -> None:
        # 도메인 엔티티 생성
        panel = Panel.create(
            type=command.panel_type,
            title=command.title,
            position=command.position,
            size=command.size
        )
        
        # 영속성 계층에 저장
        saved_panel = await self._repository.save(panel)
        
        # 도메인 이벤트 발행
        for event in saved_panel.clear_events():
            await self._event_publisher.publish(event)

class MovePanelCommandHandler(ICommandHandler[MovePanelCommand]):
    """패널 이동 명령 핸들러"""
    
    def __init__(self,
                 repository: IPanelRepository,
                 event_publisher: IEventPublisher):
        self._repository = repository
        self._event_publisher = event_publisher
    
    async def handle(self, command: MovePanelCommand) -> None:
        # 패널 조회
        panel = await self._repository.find_by_id(PanelId(command.panel_id))
        if not panel:
            raise ValueError(f"Panel {command.panel_id} not found")
        
        # 도메인 로직 실행
        panel.move_to(command.new_position)
        
        # 저장
        await self._repository.save(panel)
        
        # 이벤트 발행
        for event in panel.clear_events():
            await self._event_publisher.publish(event)
```

### 4.2 Query와 Query Handler

```python
# src/application/queries/base.py
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

TQuery = TypeVar('TQuery')
TResult = TypeVar('TResult')

class IQuery(ABC):
    """쿼리 인터페이스"""
    pass

class IQueryHandler(ABC, Generic[TQuery, TResult]):
    """쿼리 핸들러 인터페이스"""
    
    @abstractmethod
    async def handle(self, query: TQuery) -> TResult:
        pass
```

```python
# src/application/queries/panel_queries.py
from dataclasses import dataclass
from typing import Optional

from .base import IQuery
from ...domain.entities.panel import PanelType

@dataclass(frozen=True)
class GetPanelByIdQuery(IQuery):
    """ID로 패널 조회 쿼리"""
    panel_id: str

@dataclass(frozen=True)
class GetPanelsByWorkspaceQuery(IQuery):
    """워크스페이스별 패널 조회 쿼리"""
    workspace_id: str

@dataclass(frozen=True)
class SearchPanelsQuery(IQuery):
    """패널 검색 쿼리"""
    keyword: str
    panel_type: Optional[PanelType] = None
    workspace_id: Optional[str] = None
```

```python
# src/application/handlers/panel_query_handlers.py
from typing import List, Optional

from ...domain.interfaces import IPanelRepository
from ...domain.value_objects import PanelId, WorkspaceId
from ..queries.panel_queries import (
    GetPanelByIdQuery,
    GetPanelsByWorkspaceQuery,
    IQueryHandler
)
from ..dto import PanelResponse

class GetPanelByIdQueryHandler(IQueryHandler[GetPanelByIdQuery, Optional[PanelResponse]]):
    """패널 조회 쿼리 핸들러"""
    
    def __init__(self, repository: IPanelRepository):
        self._repository = repository
    
    async def handle(self, query: GetPanelByIdQuery) -> Optional[PanelResponse]:
        panel = await self._repository.find_by_id(PanelId(query.panel_id))
        if not panel:
            return None
        
        return PanelResponse.from_entity(panel)

class GetPanelsByWorkspaceQueryHandler(IQueryHandler[GetPanelsByWorkspaceQuery, List[PanelResponse]]):
    """워크스페이스별 패널 조회 핸들러"""
    
    def __init__(self, repository: IPanelRepository):
        self._repository = repository
    
    async def handle(self, query: GetPanelsByWorkspaceQuery) -> List[PanelResponse]:
        panels = await self._repository.find_by_workspace(query.workspace_id)
        return [PanelResponse.from_entity(panel) for panel in panels]
```

### 4.3 DTO 모델

```python
# src/application/dto/panel_dto.py
from dataclasses import dataclass
from typing import Dict, Optional

from ...domain.entities import Panel

@dataclass(frozen=True)
class CreatePanelRequest:
    """패널 생성 요청 DTO"""
    panel_type: str
    title: str
    position: Dict[str, int]
    size: Optional[Dict[str, int]] = None
    
    def to_command(self) -> 'CreatePanelCommand':
        from ..commands.panel_commands import CreatePanelCommand
        from ...domain.entities.panel import PanelType
        from ...domain.value_objects import Position, Size
        
        return CreatePanelCommand(
            panel_type=PanelType(self.panel_type),
            title=self.title,
            position=Position(**self.position),
            size=Size(**self.size) if self.size else None
        )

@dataclass(frozen=True)
class PanelResponse:
    """패널 응답 DTO"""
    id: str
    type: str
    title: str
    position: Dict[str, int]
    size: Dict[str, int]
    state: str
    
    @classmethod
    def from_entity(cls, panel: Panel) -> 'PanelResponse':
        return cls(
            id=str(panel.id),
            type=panel.type.value,
            title=panel.title,
            position=panel.position.to_dict(),
            size=panel.size.to_dict(),
            state=panel.state.value
        )
```

---

## 5. Infrastructure Layer - Repository 패턴

### 5.1 Repository 구현

```python
# src/infrastructure/repositories/panel_repository.py
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from ...domain.entities import Panel
from ...domain.value_objects import PanelId
from ...domain.interfaces import IPanelRepository
from ...domain.specifications import ISpecification
from ..persistence import DatabaseContext, PanelTable
from ..mappers import PanelMapper

class PanelRepository(IPanelRepository):
    """패널 리포지토리 구현"""
    
    def __init__(self,
                 db_context: DatabaseContext,
                 mapper: PanelMapper):
        self._db_context = db_context
        self._mapper = mapper
        self._cache: Dict[str, Panel] = {}
    
    async def find_by_id(self, id: PanelId) -> Optional[Panel]:
        """ID로 패널 조회"""
        # 캐시 확인
        if str(id) in self._cache:
            return self._cache[str(id)]
        
        # DB 조회
        async with self._db_context.session() as session:
            record = await session.get(PanelTable, str(id))
            if not record:
                return None
            
            # 엔티티로 변환
            panel = self._mapper.to_entity(record)
            
            # 캐시 저장
            self._cache[str(id)] = panel
            
            return panel
    
    async def find_all(self, specification: ISpecification) -> List[Panel]:
        """조건에 맞는 모든 패널 조회"""
        async with self._db_context.session() as session:
            query = session.query(PanelTable)
            
            # Specification 적용
            query = specification.apply_to(query)
            
            records = await query.all()
            return [self._mapper.to_entity(record) for record in records]
    
    async def find_by_workspace(self, workspace_id: str) -> List[Panel]:
        """워크스페이스별 패널 조회"""
        async with self._db_context.session() as session:
            query = session.query(PanelTable).filter(
                PanelTable.workspace_id == workspace_id
            )
            records = await query.all()
            return [self._mapper.to_entity(record) for record in records]
    
    async def find_by_type(self, panel_type: 'PanelType') -> List[Panel]:
        """타입별 패널 조회"""
        async with self._db_context.session() as session:
            query = session.query(PanelTable).filter(
                PanelTable.type == panel_type.value
            )
            records = await query.all()
            return [self._mapper.to_entity(record) for record in records]
    
    async def find_active(self) -> List[Panel]:
        """활성 패널 조회"""
        async with self._db_context.session() as session:
            query = session.query(PanelTable).filter(
                PanelTable.state != 'closed'
            )
            records = await query.all()
            return [self._mapper.to_entity(record) for record in records]
    
    async def save(self, entity: Panel) -> Panel:
        """패널 저장"""
        async with self._db_context.session() as session:
            # DB 레코드로 변환
            record = self._mapper.to_record(entity)
            
            # Upsert 수행
            await session.merge(record)
            await session.commit()
            
            # 버전 증가
            entity.increment_version()
            
            # 캐시 업데이트
            self._cache[str(entity.id)] = entity
            
            # 도메인 이벤트 발행
            await self._publish_events(entity)
            
            return entity
    
    async def delete(self, id: PanelId) -> bool:
        """패널 삭제"""
        async with self._db_context.session() as session:
            record = await session.get(PanelTable, str(id))
            if not record:
                return False
            
            await session.delete(record)
            await session.commit()
            
            # 캐시에서 제거
            self._cache.pop(str(id), None)
            
            return True
    
    async def _publish_events(self, panel: Panel) -> None:
        """도메인 이벤트 발행"""
        events = panel.clear_events()
        for event in events:
            await self._db_context.event_publisher.publish(event)
```

---

## 6. Presentation Layer - MVP 패턴

### 6.1 View 인터페이스 및 구현

```python
# src/presentation/views/interfaces.py
from abc import ABC, abstractmethod
from typing import Optional

class IView(ABC):
    """View 인터페이스"""
    
    @property
    @abstractmethod
    def presenter(self) -> Optional['IPresenter']:
        """연결된 Presenter"""
        pass
    
    @presenter.setter
    @abstractmethod
    def presenter(self, presenter: 'IPresenter') -> None:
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

class IMainView(IView):
    """메인 뷰 인터페이스"""
    
    @abstractmethod
    def add_panel_view(self, panel_view: 'IPanelView') -> None:
        pass
    
    @abstractmethod
    def remove_panel_view(self, panel_id: str) -> None:
        pass
    
    @abstractmethod
    def show_menu(self, menu: 'Menu') -> None:
        pass
    
    @abstractmethod
    def show_status(self, message: str, level: 'StatusLevel') -> None:
        pass

class IPanelView(IView):
    """패널 뷰 인터페이스"""
    
    @abstractmethod
    def set_title(self, title: str) -> None:
        pass
    
    @abstractmethod
    def set_content(self, widget: 'Widget') -> None:
        pass
    
    @abstractmethod
    def update_status(self, message: str, level: 'StatusLevel') -> None:
        pass
    
    @abstractmethod
    def set_state(self, state: 'PanelState') -> None:
        pass
```

### 6.2 Presenter 구현

```python
# src/presentation/presenters/main_presenter.py
from typing import Optional

from ...application.use_cases import PanelUseCases
from ...application.commands import CreatePanelCommand
from ...application.queries import GetPanelsByWorkspaceQuery
from ...application.bus import CommandBus, QueryBus
from ..views.interfaces import IMainView
from ..view_models import PanelViewModel

class MainPresenter:
    """메인 프레젠터"""
    
    def __init__(self,
                 view: IMainView,
                 use_cases: PanelUseCases,
                 command_bus: CommandBus,
                 query_bus: QueryBus):
        self._view = view
        self._use_cases = use_cases
        self._command_bus = command_bus
        self._query_bus = query_bus
        self._current_workspace_id: Optional[str] = None
        
        # 뷰에 프레젠터 설정
        self._view.presenter = self
    
    async def on_create_panel(self, panel_type: str) -> None:
        """패널 생성 처리"""
        try:
            # Use Case 실행
            panel_id = await self._use_cases.create_panel(
                panel_type=panel_type,
                title=f"New {panel_type} Panel"
            )
            
            # 패널 조회
            query = GetPanelByIdQuery(panel_id)
            panel_dto = await self._query_bus.dispatch(query)
            
            # ViewModel 변환
            view_model = PanelViewModel.from_dto(panel_dto)
            
            # View 업데이트
            panel_view = self._create_panel_view(view_model)
            self._view.add_panel_view(panel_view)
            
        except Exception as e:
            self._view.show_status(str(e), StatusLevel.ERROR)
    
    async def on_load_workspace(self, workspace_id: str) -> None:
        """워크스페이스 로드"""
        self._current_workspace_id = workspace_id
        
        # 패널 조회
        query = GetPanelsByWorkspaceQuery(workspace_id)
        panels = await self._query_bus.dispatch(query)
        
        # 뷰 업데이트
        for panel_dto in panels:
            view_model = PanelViewModel.from_dto(panel_dto)
            panel_view = self._create_panel_view(view_model)
            self._view.add_panel_view(panel_view)
```

---

## 7. 이벤트 기반 아키텍처

### 7.1 이벤트 버스 구현

```python
# src/infrastructure/messaging/event_bus.py
import asyncio
from typing import Dict, List, Callable, Any, Type
from collections import defaultdict

from ...domain.events import Event

class EventBus:
    """중앙 이벤트 버스"""
    
    def __init__(self):
        self._handlers: Dict[Type[Event], List[Callable]] = defaultdict(list)
        self._middleware: List[Callable] = []
        self._event_queue: asyncio.Queue = asyncio.Queue()
        self._processing = False
    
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
    
    def unsubscribe(self, event_type: Type[Event], handler: Callable) -> None:
        """이벤트 핸들러 제거"""
        if event_type in self._handlers:
            self._handlers[event_type].remove(handler)
```

---

## 8. 플러그인 샌드박스 및 보안

### 8.1 플러그인 인터페이스 구현

```python
# src/plugin.py
from abc import ABC, abstractmethod
from typing import Optional

from .domain.value_objects import PluginId, PluginVersion
from .application.bus import CommandBus, QueryBus

class IPlugin(ABC):
    """플러그인 기본 인터페이스"""
    
    @abstractmethod
    def initialize(self, context: 'PluginContext') -> None:
        """플러그인 초기화"""
        pass
    
    @abstractmethod
    def activate(self) -> None:
        """플러그인 활성화"""
        pass
    
    @abstractmethod
    def deactivate(self) -> None:
        """플러그인 비활성화"""
        pass
    
    @abstractmethod
    def cleanup(self) -> None:
        """리소스 정리"""
        pass
    
    @abstractmethod
    def get_metadata(self) -> 'PluginMetadata':
        """메타데이터 반환"""
        pass

class PanelManagerPlugin(IPlugin):
    """패널 관리 플러그인 구현"""
    
    def __init__(self):
        self._id = PluginId.generate()
        self._version = PluginVersion(4, 0, 0)
        self._context: Optional['PluginContext'] = None
        self._command_bus: Optional[CommandBus] = None
        self._query_bus: Optional[QueryBus] = None
    
    def initialize(self, context: 'PluginContext') -> None:
        """플러그인 초기화"""
        self._context = context
        
        # 서비스 획득
        self._command_bus = context.get_service(CommandBus)
        self._query_bus = context.get_service(QueryBus)
        
        # 핸들러 등록
        self._register_handlers()
    
    def activate(self) -> None:
        """플러그인 활성화"""
        # 이벤트 구독
        event_bus = self._context.get_service('EventBus')
        event_bus.subscribe(PanelCreatedEvent, self._on_panel_created)
    
    def deactivate(self) -> None:
        """플러그인 비활성화"""
        # 이벤트 구독 해제
        event_bus = self._context.get_service('EventBus')
        event_bus.unsubscribe(PanelCreatedEvent, self._on_panel_created)
    
    def cleanup(self) -> None:
        """리소스 정리"""
        self._context = None
        self._command_bus = None
        self._query_bus = None
    
    def get_metadata(self) -> 'PluginMetadata':
        """메타데이터 반환"""
        return PluginMetadata(
            id=str(self._id),
            name="Panel Manager Plugin",
            version=str(self._version),
            description="Advanced panel management plugin"
        )
    
    def _register_handlers(self):
        """핸들러 등록"""
        # Command 핸들러 등록
        self._command_bus.register_handler(
            CreatePanelCommand,
            CreatePanelCommandHandler(...)
        )
        
        # Query 핸들러 등록
        self._query_bus.register_handler(
            GetPanelByIdQuery,
            GetPanelByIdQueryHandler(...)
        )
    
    async def _on_panel_created(self, event: PanelCreatedEvent):
        """패널 생성 이벤트 처리"""
        print(f"Panel created: {event.title}")
```

### 8.2 권한 관리

```python
# src/infrastructure/security/permission_manager.py
from typing import Set, Dict, List
import fnmatch

class PermissionManager:
    """권한 관리자"""
    
    def __init__(self):
        self._permissions = {
            'filesystem.read': FileSystemReadPermission(),
            'filesystem.write': FileSystemWritePermission(),
            'panel.create': PanelCreatePermission(),
            'panel.modify': PanelModifyPermission(),
            'network.http': NetworkHttpPermission(),
            'database.query': DatabaseQueryPermission()
        }
    
    def check_permission(self,
                        plugin_id: str,
                        permission: str,
                        context: Dict = None) -> bool:
        """권한 확인"""
        plugin_permissions = self._get_plugin_permissions(plugin_id)
        
        if permission not in plugin_permissions:
            return False
        
        # 추가 검증
        permission_handler = self._permissions.get(permission)
        if permission_handler and context:
            return permission_handler.validate(plugin_id, context)
        
        return True

class PanelCreatePermission:
    """패널 생성 권한"""
    
    def validate(self, plugin_id: str, context: Dict) -> bool:
        """권한 검증"""
        # 최대 패널 수 제한
        max_panels = context.get('max_panels', 10)
        current_panels = context.get('current_panels', 0)
        
        return current_panels < max_panels
```

---

## 9. 테스트 전략

### 9.1 단위 테스트

```python
# tests/unit/domain/test_panel_entity.py
import pytest
from src.domain.entities import Panel
from src.domain.value_objects import PanelId, Position, Size
from src.domain.entities.panel import PanelType, PanelState
from src.domain.events import PanelCreatedEvent, PanelMovedEvent

class TestPanelEntity:
    """Panel 엔티티 테스트"""
    
    def test_create_panel(self):
        """패널 생성 테스트"""
        # Given
        panel_type = PanelType.EDITOR
        title = "Code Editor"
        position = Position(100, 100)
        
        # When
        panel = Panel.create(
            type=panel_type,
            title=title,
            position=position
        )
        
        # Then
        assert panel.type == panel_type
        assert panel.title == title
        assert panel.position == position
        assert panel.state == PanelState.NORMAL
        assert len(panel.clear_events()) == 1
        assert isinstance(panel.clear_events()[0], PanelCreatedEvent)
    
    def test_move_panel(self):
        """패널 이동 테스트"""
        # Given
        panel = Panel.create(
            type=PanelType.TERMINAL,
            title="Terminal",
            position=Position(0, 0)
        )
        new_position = Position(200, 200)
        
        # When
        panel.move_to(new_position)
        
        # Then
        assert panel.position == new_position
        assert panel.version == 2
        
        events = panel.clear_events()
        assert len(events) == 2  # Created + Moved
        assert isinstance(events[1], PanelMovedEvent)
    
    def test_resize_panel(self):
        """패널 크기 변경 테스트"""
        # Given
        panel = Panel.create(
            type=PanelType.EDITOR,
            title="Editor",
            position=Position(0, 0)
        )
        new_size = Size(1024, 768)
        
        # When
        panel.resize(new_size)
        
        # Then
        assert panel.size == new_size
        
    def test_invalid_size_for_panel_type(self):
        """패널 타입에 맞지 않는 크기 테스트"""
        # Given
        panel = Panel.create(
            type=PanelType.EDITOR,
            title="Editor",
            position=Position(0, 0)
        )
        invalid_size = Size(100, 100)  # Editor needs at least 400x300
        
        # When/Then
        with pytest.raises(ValueError):
            panel.resize(invalid_size)
```

### 9.2 통합 테스트

```python
# tests/integration/test_panel_use_cases.py
import pytest
from unittest.mock import AsyncMock, Mock

from src.application.use_cases import PanelUseCases
from src.application.commands import CreatePanelCommand
from src.application.bus import CommandBus, QueryBus
from src.domain.entities.panel import PanelType
from src.domain.value_objects import Position

@pytest.mark.asyncio
class TestPanelUseCases:
    """패널 Use Case 통합 테스트"""
    
    @pytest.fixture
    def command_bus(self):
        """Command Bus 픽스처"""
        bus = CommandBus()
        # 핸들러 등록
        return bus
    
    @pytest.fixture
    def query_bus(self):
        """Query Bus 픽스처"""
        bus = QueryBus()
        # 핸들러 등록
        return bus
    
    @pytest.fixture
    def use_cases(self, command_bus, query_bus):
        """Use Cases 픽스처"""
        return PanelUseCases(command_bus, query_bus)
    
    async def test_create_and_move_panel(self, use_cases):
        """패널 생성 및 이동 통합 테스트"""
        # Given
        panel_type = PanelType.TERMINAL
        title = "Terminal 1"
        position = Position(0, 0)
        
        # When - 패널 생성
        panel_id = await use_cases.create_panel(
            panel_type=panel_type,
            title=title,
            position=position
        )
        
        # Then
        assert panel_id is not None
        
        # When - 패널 이동
        new_position = Position(500, 500)
        await use_cases.move_panel(panel_id, new_position)
        
        # Then - 패널 조회
        panel = await use_cases.get_panel(panel_id)
        assert panel is not None
        assert panel.position == new_position
```

---

## 10. 배포 및 버전 관리

### 10.1 플러그인 패키징

```python
# tools/plugin_packager.py
import zipfile
import hashlib
import json
from pathlib import Path
from typing import Dict
from datetime import datetime

class PluginPackager:
    """플러그인 패키징 도구"""
    
    def package(self, plugin_path: Path, output_path: Path) -> Path:
        """플러그인 패키징"""
        # 매니페스트 검증
        manifest = self._validate_manifest(plugin_path)
        
        # Clean Architecture 구조 검증
        self._validate_architecture(plugin_path, manifest)
        
        # 패키지 생성
        package_name = f"{manifest['plugin']['id']}-{manifest['plugin']['version']}.plugin"
        package_file = output_path / package_name
        
        with zipfile.ZipFile(package_file, 'w', zipfile.ZIP_DEFLATED) as zf:
            # 파일 추가
            for file_path in self._get_plugin_files(plugin_path):
                arcname = file_path.relative_to(plugin_path)
                zf.write(file_path, arcname)
            
            # 메타데이터 추가
            metadata = {
                'manifest': manifest,
                'checksum': self._calculate_checksum(plugin_path),
                'created_at': datetime.utcnow().isoformat(),
                'architecture_verified': True
            }
            zf.writestr('METADATA.json', json.dumps(metadata, indent=2))
        
        # 서명
        self._sign_package(package_file)
        
        return package_file
    
    def _validate_architecture(self, plugin_path: Path, manifest: dict):
        """Clean Architecture 구조 검증"""
        architecture = manifest.get('architecture', {})
        
        if architecture.get('pattern') != 'clean-architecture':
            raise ValueError("Plugin must follow Clean Architecture pattern")
        
        # 필수 레이어 확인
        required_layers = ['domain', 'application', 'infrastructure', 'presentation']
        layers = architecture.get('layers', {})
        
        for layer in required_layers:
            if layer not in layers:
                raise ValueError(f"Missing required layer: {layer}")
            
            # 레이어 구조 확인
            layer_path = plugin_path / 'src' / layer
            if not layer_path.exists():
                raise ValueError(f"Layer directory not found: {layer}")
```

---

## 📋 개발 체크리스트

### Clean Architecture 체크리스트

- [ ] **1. 의존성 규칙**
  - [ ] 도메인 계층이 외부 의존성 없음
  - [ ] 의존성이 안쪽으로만 향함
  - [ ] 인터페이스를 통한 의존성 역전

- [ ] **2. 계층 분리**
  - [ ] Domain Layer 완전 독립
  - [ ] Application Layer의 Use Case 구현
  - [ ] Infrastructure Layer의 구체적 구현
  - [ ] Presentation Layer의 MVP 패턴

- [ ] **3. 도메인 모델**
  - [ ] Panel, Workspace, Plugin 엔티티 구현
  - [ ] Position, Size, PanelId 등 값 객체 구현
  - [ ] PanelLayoutService 등 도메인 서비스 구현

- [ ] **4. CQRS 구현**
  - [ ] Command/Query 분리
  - [ ] Command Bus 구현
  - [ ] Query Bus 구현
  - [ ] 적절한 캐싱 전략

- [ ] **5. Repository 패턴**
  - [ ] IPanelRepository, IPluginRepository 인터페이스 정의
  - [ ] 구체적 구현 분리
  - [ ] Specification 패턴 적용
  - [ ] Unit of Work 구현

- [ ] **6. 이벤트 기반**
  - [ ] 도메인 이벤트 정의
  - [ ] 이벤트 발행/구독
  - [ ] 이벤트 소싱 (선택적)

- [ ] **7. 플러그인 구현**
  - [ ] IPlugin 인터페이스 구현
  - [ ] 샌드박스 환경 준수
  - [ ] 권한 검증
  - [ ] 리소스 제한

- [ ] **8. 테스트**
  - [ ] 단위 테스트 (90% 커버리지)
  - [ ] 통합 테스트
  - [ ] E2E 테스트
  - [ ] 성능 테스트

- [ ] **9. 보안**
  - [ ] 권한 검증
  - [ ] 리소스 제한
  - [ ] 입력 검증
  - [ ] 샌드박스 격리

이 매뉴얼은 도메인 모델 및 인터페이스 정의서에 정의된 Panel, Workspace, Plugin 엔티티와 관련 값 객체, 서비스, 인터페이스를 정확히 반영하여 수정되었습니다.