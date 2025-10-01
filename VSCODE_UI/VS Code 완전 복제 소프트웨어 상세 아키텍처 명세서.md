# VS Code 완전 복제 소프트웨어 상세 아키텍처 명세서

## /window

### /window/main-window.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Electron 22+ (데스크톱 앱용)
- @monaco-editor/react ^4.4.6
- react-split-pane ^0.1.92
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /state/global-state.tsx - 전역 애플리케이션 상태
- /themes/theme-manager.tsx - 테마 적용
- /config/default-settings.json - 기본 레이아웃 설정
- /utils/event-emitter.tsx - 컴포넌트 간 통신

**제어 관계:**
- **제어하는 기능:** 모든 하위 UI 컴포넌트 렌더링, 전역 키보드 이벤트 처리, 윈도우 크기 조정 이벤트
- **제어되는 기능:** OS 윈도우 매니저, 사용자 인터랙션 이벤트

**상세 설명:**
애플리케이션의 최상위 컨테이너로서 전체 레이아웃을 관리하고 모든 하위 컴포넌트들의 생명주기를 제어합니다. 윈도우 크기 변경, 포커스 상태, 전역 키보드 단축키를 처리하며, 애플리케이션의 전체적인 상태를 관리합니다.

**세부 기능:**
- 전역 레이아웃 그리드 시스템 관리
- 키보드 포커스 트랩 및 탭 순서 관리
- 윈도우 크기 조정 시 컴포넌트 리사이징
- 전역 드래그 앤 드롭 이벤트 처리
- 멀티 모니터 지원 및 DPI 스케일링
- 전체화면 모드 토글
- 컴포넌트 간 메시지 라우팅
- 에러 바운더리 처리
- 성능 모니터링 및 메트릭 수집

### /window/title-bar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @electron/remote (Electron 환경)
- react-icons ^4.7.1

**참조 관계 (References):**
- /window/window-controls.tsx - 윈도우 제어 버튼
- /state/workspace-state.tsx - 현재 워크스페이스 정보
- /themes/color-scheme.tsx - 제목바 색상 테마

**제어 관계:**
- **제어하는 기능:** 윈도우 제목 표시, 메뉴바 표시/숨김, 윈도우 제어 버튼
- **제어되는 기능:** OS 윈도우 매니저, 사용자 클릭 이벤트

**상세 설명:**
운영체제별로 다른 네이티브 윈도우 제목바 스타일을 구현하며, 애플리케이션 제목, 현재 프로젝트명, 윈도우 제어 기능을 제공합니다.

**세부 기능:**
- OS별 네이티브 제목바 스타일 적용 (Windows/macOS/Linux)
- 현재 워크스페이스명 표시
- 수정되지 않은 파일 표시 (● 점 표시)
- 더블클릭으로 윈도우 최대화/복원
- 제목바 우클릭 컨텍스트 메뉴
- 커스텀 제목바 모드 지원
- 전체화면 모드에서 자동 숨김
- 접근성 라벨 제공

### /window/window-controls.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @electron/remote
- react-icons ^4.7.1

**참조 관계 (References):**
- /state/global-state.tsx - 윈도우 상태 관리
- /themes/icon-theme.tsx - 제어 버튼 아이콘

**제어 관계:**
- **제어하는 기능:** 윈도우 최소화/최대화/닫기/복원
- **제어되는 기능:** 사용자 클릭 이벤트, 키보드 단축키

**상세 설명:**
운영체제별 네이티브 윈도우 제어 버튼을 구현하며, 키보드 접근성과 호버 효과를 포함합니다.

**세부 기능:**
- 최소화 버튼 (Alt+F9)
- 최대화/복원 버튼 (Alt+F10)
- 닫기 버튼 (Alt+F4)
- 호버 상태 시각적 피드백
- 키보드 네비게이션 지원
- 토글 툴팁 표시
- OS별 버튼 위치 조정 (macOS: 좌측, Windows/Linux: 우측)

## /menu

### /menu/menu-bar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8
- @headlessui/react ^1.7.14

**참조 관계 (References):**
- /menu/file-menu.tsx ~ /menu/help-menu.tsx - 모든 하위 메뉴
- /keyboard/keybinding-service.tsx - 키보드 단축키
- /command-palette/command-palette.tsx - 명령 실행

**제어 관계:**
- **제어하는 기능:** 메뉴 드롭다운 표시/숨김, 키보드 네비게이션, 메뉴 항목 실행
- **제어되는 기능:** Alt 키 이벤트, 마우스 호버/클릭 이벤트

**상세 설명:**
전통적인 데스크톱 애플리케이션의 메뉴바를 구현하며, 키보드 네비게이션과 액세스 키를 지원합니다.

**세부 기능:**
- Alt 키로 메뉴바 포커스 활성화
- 키보드 화살표로 메뉴 간 이동
- 액세스 키 지원 (Alt+F, Alt+E 등)
- 메뉴 항목 검색 기능
- 최근 사용한 메뉴 하이라이트
- 컨텍스트별 메뉴 항목 활성화/비활성화
- 메뉴바 숨김/표시 토글 (Alt)
- 서브메뉴 자동 타이밍 조절

### /menu/file-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tauri-apps/api (파일 시스템 접근)

**참조 관계 (References):**
- /dialogs/file-dialogs/ - 파일 열기/저장 다이얼로그
- /workspace/workspace-manager.tsx - 워크스페이스 관리
- /state/editor-state.tsx - 에디터 상태
- /utils/file-system.tsx - 파일 시스템 유틸

**제어 관계:**
- **제어하는 기능:** 파일 CRUD 작업, 워크스페이스 관리, 최근 파일 목록
- **제어되는 기능:** 사용자 메뉴 선택, 키보드 단축키

**상세 설명:**
파일과 워크스페이스 관련 모든 작업을 담당하는 메뉴로, 파일 생성부터 프로젝트 관리까지 포괄합니다.

**세부 기능:**
- New File (Ctrl+N) - 새 파일 생성
- New Window (Ctrl+Shift+N) - 새 윈도우 열기
- Open File (Ctrl+O) - 파일 열기 다이얼로그
- Open Folder (Ctrl+K Ctrl+O) - 폴더 열기
- Open Workspace - 워크스페이스 파일 열기
- Open Recent - 최근 파일/폴더 목록 (최대 10개)
- Save (Ctrl+S) - 현재 파일 저장
- Save As (Ctrl+Shift+S) - 다른 이름으로 저장
- Save All (Ctrl+K S) - 모든 파일 저장
- Auto Save 설정 - 자동 저장 활성화/비활성화
- Close Editor (Ctrl+F4) - 현재 에디터 닫기
- Close Folder (Ctrl+K F) - 폴더 닫기
- Close Window (Ctrl+Shift+W) - 윈도우 닫기
- Exit (Alt+F4) - 애플리케이션 종료

### /menu/edit-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor API

**참조 관계 (References):**
- /editor/editor-area.tsx - 에디터 텍스트 조작
- /editor/find-replace/ - 찾기/바꾸기 기능
- /utils/clipboard.tsx - 클립보드 작업

**제어 관계:**
- **제어하는 기능:** 텍스트 편집 작업, 찾기/바꾸기, 선택 영역 조작
- **제어되는 기능:** 에디터 포커스 상태, 텍스트 선택 상태

**상세 설명:**
텍스트 편집과 관련된 모든 기본 작업을 제공하며, 고급 편집 기능도 포함합니다.

**세부 기능:**
- Undo (Ctrl+Z) - 실행 취소
- Redo (Ctrl+Y) - 다시 실행
- Cut (Ctrl+X) - 잘라내기
- Copy (Ctrl+C) - 복사
- Paste (Ctrl+V) - 붙여넣기
- Find (Ctrl+F) - 찾기 위젯 열기
- Find Next (F3) - 다음 찾기
- Find Previous (Shift+F3) - 이전 찾기
- Replace (Ctrl+H) - 바꾸기 위젯 열기
- Find in Files (Ctrl+Shift+F) - 전역 검색
- Select All (Ctrl+A) - 전체 선택
- Select Line (Ctrl+L) - 줄 선택
- Delete Line (Ctrl+Shift+K) - 줄 삭제
- Insert Line Above (Ctrl+Shift+Enter) - 위에 줄 삽입
- Insert Line Below (Ctrl+Enter) - 아래에 줄 삽입
- Move Line Up (Alt+Up) - 줄 위로 이동
- Move Line Down (Alt+Down) - 줄 아래로 이동
- Copy Line Up (Shift+Alt+Up) - 줄 위로 복사
- Copy Line Down (Shift+Alt+Down) - 줄 아래로 복사
- Indent (Tab) - 들여쓰기
- Outdent (Shift+Tab) - 내어쓰기
- Toggle Line Comment (Ctrl+/) - 줄 주석 토글
- Toggle Block Comment (Shift+Alt+A) - 블록 주석 토글

### /menu/selection-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor API

**참조 관계 (References):**
- /editor/editor-area.tsx - 텍스트 선택 영역
- /language-support/syntax-highlighting.tsx - 구문 인식

**제어 관계:**
- **제어하는 기능:** 텍스트 선택 영역 확장/축소, 다중 커서 관리
- **제어되는 기능:** 에디터 커서 위치, 선택 상태

**상세 설명:**
고급 텍스트 선택 기능을 제공하며, 다중 커서와 스마트 선택을 지원합니다.

**세부 기능:**
- Select All (Ctrl+A) - 전체 선택
- Expand Selection (Shift+Alt+Right) - 선택 영역 확장
- Shrink Selection (Shift+Alt+Left) - 선택 영역 축소
- Select to Bracket (Ctrl+Shift+\) - 괄호까지 선택
- Select All Occurrences (Ctrl+F2) - 동일 단어 모두 선택
- Add Selection to Next Find Match (Ctrl+D) - 다음 일치 항목 선택 추가
- Add Selection to Previous Find Match (Ctrl+K Ctrl+D) - 이전 일치 항목 선택 추가
- Select All Find Matches (Alt+Enter) - 모든 일치 항목 선택
- Add Cursor Above (Ctrl+Alt+Up) - 위에 커서 추가
- Add Cursor Below (Ctrl+Alt+Down) - 아래에 커서 추가
- Add Cursors to Line Ends (Shift+Alt+I) - 줄 끝에 커서 추가
- Column (Box) Selection Mode - 열 선택 모드 토글

### /menu/view-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Grid/Flexbox

**참조 관계 (References):**
- /command-palette/command-palette.tsx - 명령 팔레트
- /sidebar/sidebar-container.tsx - 사이드바 표시
- /panel/panel-container.tsx - 패널 표시
- /editor/editor-group-container.tsx - 에디터 레이아웃

**제어 관계:**
- **제어하는 기능:** UI 패널 표시/숨김, 레이아웃 변경, 줌 레벨 조정
- **제어되는 기능:** 사용자 메뉴 선택, 뷰 상태 변경

**상세 설명:**
사용자 인터페이스의 표시 옵션과 레이아웃을 관리하며, 작업 환경 커스터마이징을 제공합니다.

**세부 기능:**
- Command Palette (Ctrl+Shift+P) - 명령 팔레트 열기
- Open View (Ctrl+Q) - 뷰 빠른 열기
- Problems (Ctrl+Shift+M) - 문제점 패널 토글
- Output (Ctrl+Shift+U) - 출력 패널 토글
- Terminal (Ctrl+`) - 터미널 패널 토글
- Debug Console (Ctrl+Shift+Y) - 디버그 콘솔 토글
- Extensions (Ctrl+Shift+X) - 확장 사이드바 토글
- Explorer (Ctrl+Shift+E) - 탐색기 사이드바 토글
- Search (Ctrl+Shift+F) - 검색 사이드바 토글
- Source Control (Ctrl+Shift+G) - 소스 제어 사이드바 토글
- Run and Debug (Ctrl+Shift+D) - 디버그 사이드바 토글
- Toggle Sidebar (Ctrl+B) - 사이드바 표시/숨김
- Toggle Panel (Ctrl+J) - 패널 표시/숨김
- Toggle Zen Mode (Ctrl+K Z) - 젠 모드 토글
- Toggle Fullscreen (F11) - 전체화면 토글
- Zoom In (Ctrl+=) - 화면 확대
- Zoom Out (Ctrl+-) - 화면 축소
- Reset Zoom (Ctrl+0) - 줌 초기화
- Split Editor Right (Ctrl+\) - 에디터 우측 분할
- Split Editor Down - 에디터 하단 분할
- Toggle Editor Group Layout - 에디터 그룹 레이아웃 변경
- Toggle Minimap - 미니맵 표시/숨김
- Toggle Word Wrap (Alt+Z) - 자동 줄바꿈 토글
- Toggle Render Whitespace - 공백 문자 표시 토글

### /menu/go-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor API
- Language Server Protocol Client

**참조 관계 (References):**
- /editor/editor-area.tsx - 커서 이동
- /language-support/code-navigation.tsx - 코드 네비게이션
- /command-palette/quick-open.tsx - 빠른 열기

**제어 관계:**
- **제어하는 기능:** 커서 이동, 파일 네비게이션, 심볼 점프
- **제어되는 기능:** 에디터 포커스, 네비게이션 히스토리

**상세 설명:**
코드 네비게이션과 파일 간 이동을 위한 기능들을 제공하며, 언어 서버와 연동하여 정확한 심볼 정보를 제공합니다.

**세부 기능:**
- Back (Alt+Left) - 이전 위치로 이동
- Forward (Alt+Right) - 다음 위치로 이동
- Last Edit Location (Ctrl+K Ctrl+Q) - 마지막 편집 위치로 이동
- Go to File (Ctrl+P) - 파일로 이동
- Go to Symbol in File (Ctrl+Shift+O) - 파일 내 심볼로 이동
- Go to Symbol in Workspace (Ctrl+T) - 워크스페이스 심볼로 이동
- Go to Definition (F12) - 정의로 이동
- Go to Type Definition (Ctrl+F12) - 타입 정의로 이동
- Go to Implementation (Ctrl+Shift+F12) - 구현으로 이동
- Go to References (Shift+F12) - 참조로 이동
- Go to Line (Ctrl+G) - 줄 번호로 이동
- Go to Bracket (Ctrl+Shift+\) - 일치하는 괄호로 이동
- Next Problem (F8) - 다음 문제로 이동
- Previous Problem (Shift+F8) - 이전 문제로 이동
- Next Change (Alt+F3) - 다음 변경사항으로 이동
- Previous Change (Shift+Alt+F3) - 이전 변경사항으로 이동

### /menu/run-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Debug Adapter Protocol
- Node.js Child Process API

**참조 관계 (References):**
- /sidebar/debug/debug-panel.tsx - 디버그 패널
- /panel/debug-console/debug-console.tsx - 디버그 콘솔
- /language-support/language-server-client.tsx - 언어 서버

**제어 관계:**
- **제어하는 기능:** 디버깅 세션 시작/중지, 중단점 관리, 코드 실행
- **제어되는 기능:** 디버거 상태, 프로세스 실행 상태

**상세 설명:**
코드 실행과 디버깅을 위한 모든 기능을 제공하며, 다양한 언어와 런타임 환경을 지원합니다.

**세부 기능:**
- Start Debugging (F5) - 디버깅 시작
- Start Without Debugging (Ctrl+F5) - 디버깅 없이 실행
- Stop Debugging (Shift+F5) - 디버깅 중지
- Restart Debugging (Ctrl+Shift+F5) - 디버깅 재시작
- Step Over (F10) - 한 줄 실행
- Step Into (F11) - 함수 내부로 들어가기
- Step Out (Shift+F11) - 함수에서 나오기
- Continue (F5) - 계속 실행
- Toggle Breakpoint (F9) - 중단점 토글
- Conditional Breakpoint - 조건부 중단점 설정
- Logpoint - 로그 포인트 설정
- Remove All Breakpoints - 모든 중단점 제거
- Enable All Breakpoints - 모든 중단점 활성화
- Disable All Breakpoints - 모든 중단점 비활성화
- Add Configuration - 디버그 구성 추가
- Open Configurations - launch.json 열기

### /menu/terminal-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- xterm.js ^5.1.0
- node-pty ^0.10.1

**참조 관계 (References):**
- /panel/terminal/terminal-panel.tsx - 터미널 패널
- /panel/terminal/terminal-instance.tsx - 터미널 인스턴스

**제어 관계:**
- **제어하는 기능:** 터미널 세션 생성/삭제, 터미널 분할, 프로세스 제어
- **제어되는 기능:** 사용자 메뉴 선택, 터미널 프로세스 상태

**상세 설명:**
통합 터미널의 모든 관리 기능을 제공하며, 여러 셸과 운영체제를 지원합니다.

**세부 기능:**
- New Terminal (Ctrl+Shift+`) - 새 터미널 생성
- Split Terminal (Ctrl+Shift+5) - 터미널 분할
- Kill Terminal - 터미널 종료
- Kill All Terminals - 모든 터미널 종료
- Rename Terminal - 터미널 이름 변경
- Change Icon - 터미널 아이콘 변경
- Color Theme - 터미널 색상 테마 변경
- Select Default Shell - 기본 셸 선택
- Run Selected Text in Terminal - 선택된 텍스트 터미널에서 실행
- Run Active File in Terminal - 현재 파일 터미널에서 실행
- Clear Terminal - 터미널 화면 지우기
- Scroll to Top - 터미널 최상단으로 스크롤
- Scroll to Bottom - 터미널 최하단으로 스크롤
- Find in Terminal - 터미널 내 검색

### /menu/help-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Electron Shell API

**참조 관계 (References):**
- /dialogs/about/about-dialog.tsx - 정보 다이얼로그
- /keyboard/keybinding-service.tsx - 키보드 단축키 정보

**제어 관계:**
- **제어하는 기능:** 도움말 창 열기, 외부 링크 열기, 정보 표시
- **제어되는 기능:** 사용자 메뉴 선택

**상세 설명:**
사용자 도움말과 지원 정보를 제공하며, 외부 리소스 링크와 애플리케이션 정보를 표시합니다.

**세부 기능:**
- Welcome Tab - 시작 페이지 열기
- Show All Commands - 명령 팔레트 열기
- Documentation - 온라인 문서 열기
- Release Notes - 릴리스 노트 보기
- Keyboard Shortcuts (Ctrl+K Ctrl+S) - 키보드 단축키 편집기
- Video Tutorials - 비디오 튜토리얼 링크
- Tips and Tricks - 팁과 요령 페이지
- Join Us on YouTube - YouTube 채널 링크
- Search Feature Requests - 기능 요청 검색
- Report Issue - 이슈 리포트 페이지
- View License - 라이선스 정보
- Privacy Statement - 개인정보 처리방침
- About - 애플리케이션 정보 다이얼로그

### /menu/context-menu.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @floating-ui/react ^0.19.2

**참조 관계 (References):**
- 모든 UI 컴포넌트 (컨텍스트별 메뉴 제공)
- /keyboard/keybinding-service.tsx - 단축키 표시

**제어 관계:**
- **제어하는 기능:** 컨텍스트별 메뉴 표시, 메뉴 항목 실행
- **제어되는 기능:** 우클릭 이벤트, 키보드 메뉴 키 (Shift+F10)

**상세 설명:**
상황에 맞는 컨텍스트 메뉴를 동적으로 생성하고 표시하며, 키보드 접근성을 지원합니다.

**세부 기능:**
- 에디터 컨텍스트 메뉴 (Cut, Copy, Paste, Go to Definition 등)
- 파일 탐색기 컨텍스트 메뉴 (Rename, Delete, Copy Path 등)
- 탭 컨텍스트 메뉴 (Close, Close Others, Close All 등)
- 터미널 컨텍스트 메뉴 (Copy, Paste, Select All 등)
- 사이드바 컨텍스트 메뉴 (Reset Size, Hide 등)
- 상태바 컨텍스트 메뉴 (Hide Status Bar 등)
- 동적 메뉴 항목 생성
- 키보드 네비게이션 지원
- 메뉴 외부 클릭 시 자동 닫기
- 접근성 역할(role) 지원

## /activity-bar

### /activity-bar/activity-bar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Grid Layout
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /activity-bar/*-icon.tsx - 모든 액티비티 아이콘들
- /state/global-state.tsx - 현재 활성 패널 상태
- /themes/icon-theme.tsx - 아이콘 테마

**제어 관계:**
- **제어하는 기능:** 사이드바 패널 전환, 아이콘 상태 표시, 뱃지 카운트
- **제어되는 기능:** 사용자 클릭/키보드 이벤트, 패널 상태 변화

**상세 설명:**
VS Code의 주요 기능 영역에 빠르게 접근할 수 있는 세로 네비게이션 바로, 각 기능별 상태 정보를 시각적으로 표시합니다.

**세부 기능:**
- 수직 아이콘 레이아웃 관리
- 활성 패널 하이라이트 표시
- 키보드 포커스 순환 (Tab/Shift+Tab)
- 뱃지 애니메이션 효과
- 툴팁 표시 (호버 시)
- 우클릭 컨텍스트 메뉴
- 아이콘 순서 커스터마이징
- 접근성 라벨 제공
- 패널 토글 상태 관리

### /activity-bar/explorer-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /sidebar/explorer/explorer-panel.tsx - 탐색기 패널
- /state/workspace-state.tsx - 워크스페이스 파일 상태

**제어 관계:**
- **제어하는 기능:** 탐색기 사이드바 표시/숨김
- **제어되는 기능:** 사용자 클릭 이벤트, 키보드 단축키 (Ctrl+Shift+E)

**상세 설명:**
파일 탐색기 패널의 진입점 역할을 하며, 워크스페이스의 파일 변경 상태를 반영합니다.

**세부 기능:**
- 파일 탐색기 아이콘 표시
- 클릭 시 탐색기 패널 토글
- 키보드 단축키 지원 (Ctrl+Shift+E)
- 활성 상태 시각적 표시
- 워크스페이스 로드 상태 표시
- 접근성 라벨: "Explorer"

### /activity-bar/search-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /sidebar/search/search-panel.tsx - 검색 패널
- /search/search-engine.tsx - 검색 엔진 상태

**제어 관계:**
- **제어하는 기능:** 검색 사이드바 표시/숨김
- **제어되는 기능:** 사용자 클릭 이벤트, 키보드 단축키 (Ctrl+Shift+F)

**상세 설명:**
전역 검색 기능의 진입점이며, 현재 검색 상태와 결과 수를 표시합니다.

**세부 기능:**
- 검색 아이콘 표시
- 클릭 시 검색 패널 토글
- 키보드 단축키 지원 (Ctrl+Shift+F)
- 검색 결과 카운트 뱃지 표시
- 검색 진행 중 로딩 표시
- 접근성 라벨: "Search"

### /activity-bar/source-control-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /sidebar/source-control/scm-panel.tsx - 소스 제어 패널
- /git/git-service.tsx - Git 상태 정보

**제어 관계:**
- **제어하는 기능:** 소스 제어 사이드바 표시/숨김, Git 상태 표시
- **제어되는 기능:** Git 파일 변경 이벤트, 사용자 클릭 이벤트

**상세 설명:**
Git 소스 제어 기능의 진입점이며, 변경된 파일 수와 브랜치 상태를 실시간으로 표시합니다.

**세부 기능:**
- Git 브랜치 아이콘 표시
- 변경된 파일 수 뱃지 표시
- 클릭 시 소스 제어 패널 토글
- 키보드 단축키 지원 (Ctrl+Shift+G)
- Git 상태별 아이콘 변경 (Clean, Modified, Ahead/Behind)
- Merge 충돌 시 경고 표시
- 접근성 라벨: "Source Control"

### /activity-bar/debug-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /sidebar/debug/debug-panel.tsx - 디버그 패널
- /menu/run-menu.tsx - 실행 메뉴

**제어 관계:**
- **제어하는 기능:** 디버그 사이드바 표시/숨김, 디버깅 상태 표시
- **제어되는 기능:** 디버깅 세션 상태, 사용자 클릭 이벤트

**상세 설명:**
디버깅 기능의 진입점이며, 현재 디버깅 세션 상태를 시각적으로 표시합니다.

**세부 기능:**
- 디버그 아이콘 표시
- 클릭 시 디버그 패널 토글
- 키보드 단축키 지원 (Ctrl+Shift+D)
- 디버깅 중 상태 표시 (Running, Paused, Stopped)
- 중단점 개수 뱃지 표시
- 디버깅 세션 활성화 시 색상 변경
- 접근성 라벨: "Run and Debug"

### /activity-bar/extensions-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /sidebar/extensions/extensions-panel.tsx - 확장 패널
- /extensions/extension-manager.tsx - 확장 관리자

**제어 관계:**
- **제어하는 기능:** 확장 사이드바 표시/숨김, 업데이트 알림 표시
- **제어되는 기능:** 확장 업데이트 상태, 사용자 클릭 이벤트

**상세 설명:**
확장 관리 기능의 진입점이며, 업데이트 가능한 확장 수를 표시합니다.

**세부 기능:**
- 확장 아이콘 표시
- 클릭 시 확장 패널 토글
- 키보드 단축키 지원 (Ctrl+Shift+X)
- 업데이트 가능한 확장 수 뱃지 표시
- 확장 설치/제거 시 애니메이션
- 추천 확장 알림 표시
- 접근성 라벨: "Extensions"

### /activity-bar/accounts-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /auth/auth-service.tsx - 인증 서비스
- /sync/settings-sync.tsx - 설정 동기화

**제어 관계:**
- **제어하는 기능:** 계정 메뉴 표시, 로그인/로그아웃, 동기화 상태
- **제어되는 기능:** 인증 상태 변화, 사용자 클릭 이벤트

**상세 설명:**
사용자 계정 관리와 설정 동기화 기능을 제공하며, 로그인 상태를 표시합니다.

**세부 기능:**
- 계정 아이콘 표시 (로그인/로그아웃 상태별)
- 클릭 시 계정 메뉴 드롭다운
- 동기화 진행 상태 표시
- 사용자 아바타 이미지 표시
- 여러 계정 지원 (GitHub, Microsoft)
- 동기화 충돌 알림
- 접근성 라벨: "Accounts"

### /activity-bar/settings-icon.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /dialogs/preferences/preferences-dialog.tsx - 설정 다이얼로그
- /keyboard/keybinding-service.tsx - 키보드 설정

**제어 관계:**
- **제어하는 기능:** 설정 메뉴 표시, 설정 페이지 열기
- **제어되는 기능:** 사용자 클릭 이벤트

**상세 설명:**
애플리케이션 설정과 키보드 단축키 관리 기능의 진입점입니다.

**세부 기능:**
- 설정 기어 아이콘 표시
- 클릭 시 설정 메뉴 드롭다운
- 키보드 단축키 지원 (Ctrl+,)
- 설정 페이지 직접 열기
- 키보드 단축키 편집기 열기
- 사용자/워크스페이스 설정 구분
- 접근성 라벨: "Manage"

## /sidebar

### /sidebar/sidebar-container.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Flexbox/Grid
- react-split-pane ^0.1.92

**참조 관계 (References):**
- /sidebar/explorer/ ~ /sidebar/extensions/ - 모든 사이드바 패널들
- /state/global-state.tsx - 활성 패널 상태
- /activity-bar/activity-bar.tsx - 패널 전환 이벤트

**제어 관계:**
- **제어하는 기능:** 패널 전환, 사이드바 크기 조절, 패널 렌더링
- **제어되는 기능:** 액티비티바 선택 상태, 사용자 크기 조절 이벤트

**상세 설명:**
사이드바의 최상위 컨테이너로서 다양한 패널들을 동적으로 렌더링하고 관리합니다.

**세부 기능:**
- 동적 패널 전환 및 렌더링
- 사이드바 너비 조절 (드래그 리사이징)
- 패널 전환 애니메이션
- 최소/최대 너비 제한
- 사이드바 토글 (숨김/표시)
- 키보드 포커스 관리
- 패널별 상태 보존
- 반응형 레이아웃 지원

## /sidebar/explorer/

### /sidebar/explorer/explorer-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8
- @dnd-kit/core ^6.0.8 (드래그앤드롭)

**참조 관계 (References):**
- /sidebar/explorer/file-tree.tsx - 파일 트리뷰
- /sidebar/explorer/outline-view.tsx - 아웃라인 뷰
- /sidebar/explorer/timeline-view.tsx - 타임라인 뷰
- /workspace/workspace-manager.tsx - 워크스페이스 관리

**제어 관계:**
- **제어하는 기능:** 파일 시스템 표시, 파일 CRUD 작업, 워크스페이스 관리
- **제어되는 기능:** 파일 시스템 변경 이벤트, 사용자 파일 조작

**상세 설명:**
VS Code의 파일 탐색기 기능을 완전히 재현하며, 파일 관리와 프로젝트 구조 탐색을 제공합니다.

**세부 기능:**
- 다중 워크스페이스 폴더 지원
- 파일/폴더 생성, 삭제, 이름 변경
- 드래그앤드롭을 통한 파일 이동
- 파일 복사/붙여넣기
- 파일 검색 및 필터링
- Git 상태 표시 (modified, untracked, staged)
- 파일 타입별 아이콘 표시
- 즐겨찾기 폴더 지원
- 숨김 파일 표시/숨김 토글
- 컨텍스트 메뉴 (우클릭)
- 키보드 네비게이션
- 파일 시스템 감시 및 자동 새로고침

### /sidebar/explorer/file-tree.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3 (가상화 스크롤)
- @dnd-kit/sortable ^7.0.2

**참조 관계 (References):**
- /sidebar/explorer/file-item.tsx - 개별 파일 항목
- /utils/file-system.tsx - 파일 시스템 유틸
- /themes/icon-theme.tsx - 파일 아이콘

**제어 관계:**
- **제어하는 기능:** 트리 구조 렌더링, 펼치기/접기, 파일 선택
- **제어되는 기능:** 파일 시스템 변경, 사용자 인터랙션

**상세 설명:**
계층적 파일 구조를 트리 형태로 표시하며, 대용량 디렉토리도 효율적으로 처리합니다.

**세부 기능:**
- 가상화된 트리 렌더링 (성능 최적화)
- 폴더 펼치기/접기 상태 관리
- 지연 로딩 (폴더 펼칠 때 로드)
- 다중 선택 지원 (Ctrl+Click, Shift+Click)
- 키보드 화살표 네비게이션
- 타입어헤드 검색 (타이핑으로 파일 찾기)
- 드래그앤드롭 시각적 피드백
- 트리 상태 영속화 (새로고침 후에도 유지)
- 접근성 트리 역할 지원
- 스크롤 위치 복원

### /sidebar/explorer/file-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons 라이브러리

**참조 관계 (References):**
- /themes/icon-theme.tsx - 파일 타입별 아이콘
- /git/git-service.tsx - Git 상태 정보
- /editor/editor-area.tsx - 파일 열기

**제어 관계:**
- **제어하는 기능:** 파일/폴더 표시, 상태 표시, 인터랙션 처리
- **제어되는 기능:** Git 상태 변경, 파일 수정 상태

**상세 설명:**
개별 파일과 폴더를 표현하는 컴포넌트로, 다양한 상태 정보를 시각적으로 표시합니다.

**세부 기능:**
- 파일 타입별 아이콘 표시
- Git 상태 색상 표시 (수정됨, 추가됨, 삭제됨)
- 파일명 인라인 편집 (F2 키)
- 호버 효과 및 선택 상태 표시
- 더블클릭으로 파일 열기
- 우클릭 컨텍스트 메뉴
- 파일 크기 및 수정 날짜 툴팁
- 읽기 전용 파일 표시
- 심볼릭 링크 표시
- 접근성 라벨 제공

### /sidebar/explorer/workspace-header.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /workspace/workspace-manager.tsx - 워크스페이스 관리
- /dialogs/file-dialogs/open-folder-dialog.tsx - 폴더 열기

**제어 관계:**
- **제어하는 기능:** 워크스페이스 정보 표시, 폴더 관리 버튼
- **제어되는 기능:** 워크스페이스 변경 이벤트

**상세 설명:**
현재 워크스페이스의 정보를 표시하고 워크스페이스 관리 기능을 제공합니다.

**세부 기능:**
- 워크스페이스 이름 표시
- 폴더 경로 툴팁
- 새 파일/폴더 생성 버튼
- 폴더 새로고침 버튼
- 탐색기 접기 버튼
- 워크스페이스 닫기 버튼
- 워크스페이스 설정 버튼
- 다중 워크스페이스 탭 표시

### /sidebar/explorer/outline-view.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Language Server Protocol Client

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 심볼 정보
- /editor/editor-area.tsx - 현재 에디터 파일

**제어 관계:**
- **제어하는 기능:** 코드 구조 표시, 심볼 네비게이션
- **제어되는 기능:** 에디터 파일 변경, 언어 서버 응답

**상세 설명:**
현재 파일의 코드 구조(클래스, 함수, 변수 등)를 트리 형태로 표시하여 빠른 네비게이션을 제공합니다.

**세부 기능:**
- 코드 심볼 트리 표시 (클래스, 함수, 변수, 상수)
- 심볼 타입별 아이콘 표시
- 클릭 시 해당 심볼로 이동
- 심볼 이름으로 검색/필터링
- 심볼 정렬 옵션 (이름순, 위치순, 타입순)
- 현재 커서 위치 심볼 하이라이트
- 심볼 범위 표시
- 접근 제한자 표시 (public, private, protected)
- 언어별 심볼 지원

### /sidebar/explorer/timeline-view.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- date-fns ^2.29.3

**참조 관계 (References):**
- /git/git-service.tsx - Git 이력 정보
- /editor/editor-area.tsx - 현재 파일

**제어 관계:**
- **제어하는 기능:** 파일 이력 표시, 변경사항 시각화
- **제어되는 기능:** Git 커밋 이벤트, 파일 변경 이벤트

**상세 설명:**
선택된 파일의 변경 이력을 시간순으로 표시하여 파일의 진화 과정을 추적할 수 있게 합니다.

**세부 기능:**
- Git 커밋 이력 타임라인 표시
- 각 커밋의 변경사항 요약
- 커밋 날짜/시간 표시
- 커밋 작성자 정보
- 커밋 메시지 표시
- 특정 커밋으로 파일 내용 비교
- 파일 생성/수정/삭제 이벤트 표시
- 브랜치 정보 표시
- 상대적 시간 표시 (1시간 전, 어제 등)

## /sidebar/search/

### /sidebar/search/search-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tanstack/react-query ^4.24.6
- worker-timers ^7.0.40

**참조 관계 (References):**
- /sidebar/search/search-input.tsx - 검색 입력
- /sidebar/search/search-results.tsx - 검색 결과
- /search/search-engine.tsx - 검색 엔진

**제어 관계:**
- **제어하는 기능:** 전역 검색 실행, 검색 옵션 관리, 결과 표시
- **제어되는 기능:** 사용자 검색 쿼리, 파일 시스템 변경

**상세 설명:**
워크스페이스 전체에서 텍스트를 검색하고 바꾸는 강력한 기능을 제공하며, 정규식과 다양한 필터를 지원합니다.

**세부 기능:**
- 전역 텍스트 검색 및 바꾸기
- 정규식 패턴 지원
- 대소문자 구분/무시 옵션
- 전체 단어 일치 옵션
- 파일 타입 필터링 (include/exclude)
- 폴더별 검색 범위 제한
- 검색 결과 그룹화 (파일별)
- 실시간 검색 (타이핑 중)
- 검색 히스토리 관리
- 바꾸기 미리보기
- 일괄 바꾸기 기능
- 검색 진행률 표시

### /sidebar/search/search-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /search/search-engine.tsx - 검색 실행
- /utils/debounce.tsx - 입력 디바운싱

**제어 관계:**
- **제어하는 기능:** 검색어 입력, 검색 옵션 토글
- **제어되는 기능:** 사용자 키보드 입력, 검색 히스토리

**상세 설명:**
검색어를 입력받고 다양한 검색 옵션을 제어하는 입력 필드입니다.

**세부 기능:**
- 검색어 입력 필드
- 검색 히스토리 드롭다운 (위/아래 화살표)
- 정규식 토글 버튼 (.*)
- 대소문자 구분 토글 버튼 (Aa)
- 전체 단어 일치 토글 버튼 (Ab)
- 검색어 자동완성
- 입력 디바운싱 (300ms)
- 검색 단축키 지원 (Ctrl+Shift+F)
- 클리어 버튼 (X)
- 검색어 유효성 검사

### /sidebar/search/replace-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /search/search-engine.tsx - 바꾸기 실행
- /sidebar/search/search-input.tsx - 검색어 연동

**제어 관계:**
- **제어하는 기능:** 바꾸기 텍스트 입력, 바꾸기 실행
- **제어되는 기능:** 사용자 입력, 검색 결과 상태

**상세 설명:**
검색된 텍스트를 바꿀 새로운 텍스트를 입력받고 바꾸기 작업을 실행합니다.

**세부 기능:**
- 바꾸기 텍스트 입력 필드
- 바꾸기 히스토리 관리
- 전체 바꾸기 버튼
- 선택 항목 바꾸기 버튼
- 바꾸기 미리보기 모드
- 정규식 캡처 그룹 지원 ($1, $2 등)
- 바꾸기 단축키 지원 (Ctrl+H)
- 실행 취소 지원
- 바꾸기 진행률 표시

### /sidebar/search/search-results.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /editor/editor-area.tsx - 검색 결과 열기
- /themes/syntax-highlighting.tsx - 코드 하이라이팅

**제어 관계:**
- **제어하는 기능:** 검색 결과 표시, 결과 네비게이션
- **제어되는 기능:** 검색 엔진 결과, 사용자 선택

**상세 설명:**
검색 결과를 파일별로 그룹화하여 표시하고, 각 결과로의 빠른 네비게이션을 제공합니다.

**세부 기능:**
- 파일별 검색 결과 그룹화
- 가상화된 결과 목록 (대량 결과 처리)
- 일치 항목 하이라이팅
- 줄 번호 표시
- 파일 경로 표시
- 결과 클릭 시 에디터에서 열기
- 결과 개수 표시 (X results in Y files)
- 파일별 펼치기/접기
- 컨텍스트 줄 표시 (앞뒤 몇 줄)
- 바꾸기 체크박스 (일괄 바꾸기용)
- 결과 내 재검색
- 키보드 네비게이션 (위/아래 화살표)

### /sidebar/search/search-filters.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- glob ^8.1.0

**참조 관계 (References):**
- /search/search-engine.tsx - 필터 적용
- /workspace/workspace-manager.tsx - 워크스페이스 구조

**제어 관계:**
- **제어하는 기능:** 검색 범위 필터링, 파일 타입 제한
- **제어되는 기능:** 사용자 필터 설정

**상세 설명:**
검색 범위를 세밀하게 제어할 수 있는 다양한 필터 옵션을 제공합니다.

**세부 기능:**
- 포함할 파일 패턴 (files to include)
- 제외할 파일 패턴 (files to exclude)
- 글롭 패턴 지원 (*.js, **/*.ts 등)
- 폴더별 필터링
- 파일 크기 제한
- 수정 날짜 필터
- Git 무시 파일 준수 옵션
- 숨김 파일 포함/제외
- 바이너리 파일 제외
- 필터 프리셋 저장/로드
- 필터 히스토리
- 필터 초기화 버튼

## /sidebar/source-control/

### /sidebar/source-control/scm-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @octokit/rest ^19.0.7
- simple-git ^3.16.0

**참조 관계 (References):**
- /git/git-service.tsx - Git 작업 실행
- /sidebar/source-control/changes-list.tsx - 변경사항 목록
- /sidebar/source-control/commit-box.tsx - 커밋 인터페이스

**제어 관계:**
- **제어하는 기능:** Git 저장소 상태 표시, 버전 관리 작업
- **제어되는 기능:** Git 상태 변경, 파일 수정 이벤트

**상세 설명:**
Git 버전 관리의 중앙 제어 패널로서, 모든 Git 작업을 통합 관리합니다.

**세부 기능:**
- Git 저장소 상태 모니터링
- 브랜치 정보 표시
- 원격 저장소 동기화 상태
- 커밋, 푸시, 풀 작업
- 스테이징 영역 관리
- 변경사항 diff 보기
- 브랜치 생성/전환/병합
- 충돌 해결 인터페이스
- 스태시 관리
- Git 설정 관리
- 원격 저장소 관리
- Git 히스토리 보기

### /sidebar/source-control/changes-list.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /git/git-service.tsx - Git 상태 정보
- /editor/diff-editor/diff-editor.tsx - 변경사항 비교

**제어 관계:**
- **제어하는 기능:** 변경된 파일 목록 표시, 스테이징 작업
- **제어되는 기능:** Git 파일 상태 변경

**상세 설명:**
Git에서 추적하는 모든 파일 변경사항을 카테고리별로 표시하고 관리합니다.

**세부 기능:**
- Staged Changes 섹션
- Changes 섹션 (Unstaged)
- Merge Changes 섹션 (충돌 시)
- 파일별 Git 상태 아이콘 (M, A, D, U, R)
- 개별 파일 스테이지/언스테이지
- 파일 diff 보기 (클릭)
- 파일 되돌리기 (discard changes)
- 드래그앤드롭으로 스테이징
- 전체 스테이지/언스테이지 버튼
- 변경사항 개수 표시
- 파일 경로 표시
- 키보드 네비게이션

### /sidebar/source-control/commit-box.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /git/git-service.tsx - 커밋 실행
- /sidebar/source-control/changes-list.tsx - 스테이징 상태

**제어 관계:**
- **제어하는 기능:** 커밋 메시지 입력, 커밋 실행
- **제어되는 기능:** 스테이징 상태, 사용자 입력

**상세 설명:**
Git 커밋을 위한 메시지 입력과 커밋 옵션을 제공하는 인터페이스입니다.

**세부 기능:**
- 커밋 메시지 텍스트 에어리어
- 커밋 버튼 (Ctrl+Enter)
- Commit & Push 옵션
- Amend 옵션 (이전 커밋 수정)
- 커밋 메시지 히스토리
- 커밋 메시지 템플릿
- 서명된 커밋 옵션
- Co-authored-by 태그 지원
- 커밋 메시지 유효성 검사
- 자동 완성 (브랜치명, 이슈 번호)
- 이모지 삽입 지원

### /sidebar/source-control/branch-status.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @octokit/rest ^19.0.7

**참조 관계 (References):**
- /git/git-service.tsx - 브랜치 정보
- /git/git-history.tsx - 브랜치 히스토리

**제어 관계:**
- **제어하는 기능:** 브랜치 상태 표시, 동기화 작업
- **제어되는 기능:** Git 브랜치 변경, 원격 저장소 상태

**상세 설명:**
현재 브랜치의 상태와 원격 저장소와의 동기화 정보를 표시합니다.

**세부 기능:**
- 현재 브랜치명 표시
- Ahead/Behind 커밋 수 표시
- 업스트림 브랜치 정보
- Pull/Push 버튼
- Sync 버튼 (Pull & Push)
- 브랜치 전환 드롭다운
- 새 브랜치 생성
- 브랜치 삭제
- 원격 브랜치 추적 설정
- 브랜치 보호 상태 표시
- 풀 리퀘스트 연동 정보

### /sidebar/source-control/merge-conflicts.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- diff3 ^0.0.3

**참조 관계 (References):**
- /git/git-merge.tsx - 병합 작업
- /editor/diff-editor/diff-editor.tsx - 3-way 머지 에디터

**제어 관계:**
- **제어하는 기능:** 충돌 파일 표시, 충돌 해결 도구
- **제어되는 기능:** Git 병합 상태, 충돌 해결 상태

**상세 설명:**
Git 병합 충돌이 발생했을 때 충돌을 해결할 수 있는 도구를 제공합니다.

**세부 기능:**
- 충돌 파일 목록 표시
- 3-way 병합 에디터 열기
- Accept Current/Incoming/Both 옵션
- 수동 충돌 해결 지원
- 충돌 마커 표시 (<<<<<<<, =======, >>>>>>>)
- 충돌 해결 진행률 표시
- 해결 완료 파일 표시
- 병합 중단 옵션
- 병합 커밋 생성
- 충돌 히스토리 보기
- 자동 병합 도구 연동

## /sidebar/debug/

### /sidebar/debug/debug-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- vscode-debug-protocol ^1.51.0
- ws ^8.13.0

**참조 관계 (References):**
- /sidebar/debug/debug-toolbar.tsx - 디버그 제어
- /sidebar/debug/variables-view.tsx - 변수 보기
- /api/debug-adapter-protocol.tsx - DAP 통신

**제어 관계:**
- **제어하는 기능:** 디버깅 세션 관리, 디버그 UI 총괄
- **제어되는 기능:** 디버거 상태 변경, 사용자 디버그 명령

**상세 설명:**
디버깅 기능의 중앙 제어 패널로서 모든 디버깅 관련 정보와 제어를 통합 관리합니다.

**세부 기능:**
- 디버깅 구성 관리 (launch.json)
- 디버깅 세션 시작/중지/재시작
- 다중 디버깅 세션 지원
- 디버깅 어댑터 연결 관리
- 디버깅 상태 표시
- 예외 설정 관리
- 조건부 중단점 지원
- 로그 포인트 관리
- 디버깅 콘솔 연동
- 호출 스택 네비게이션
- 변수 감시 및 수정
- 디버깅 히스토리

### /sidebar/debug/debug-toolbar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 디버그 명령 실행
- /menu/run-menu.tsx - 실행 메뉴 연동

**제어 관계:**
- **제어하는 기능:** 디버그 실행 제어 (계속, 단계 실행 등)
- **제어되는 기능:** 디버거 실행 상태, 키보드 단축키

**상세 설명:**
디버깅 중 실행 흐름을 제어하는 핵심 버튼들을 제공합니다.

**세부 기능:**
- Continue (F5) - 실행 계속
- Pause - 실행 일시정지
- Step Over (F10) - 한 줄 실행
- Step Into (F11) - 함수 내부로 들어가기
- Step Out (Shift+F11) - 함수에서 나오기
- Restart (Ctrl+Shift+F5) - 디버깅 재시작
- Stop (Shift+F5) - 디버깅 중지
- Hot Reload - 핫 리로드 (지원되는 언어)
- 디버깅 구성 선택 드롭다운
- 실행 상태 표시 (실행 중, 일시정지, 중지됨)

### /sidebar/debug/variables-view.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-json-tree ^0.17.0

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 변수 정보 요청
- /utils/object-inspector.tsx - 객체 탐색기

**제어 관계:**
- **제어하는 기능:** 변수 값 표시, 변수 수정
- **제어되는 기능:** 디버거 실행 상태, 스코프 변경

**상세 설명:**
현재 실행 컨텍스트의 모든 변수를 카테고리별로 표시하고 실시간 수정을 지원합니다.

**세부 기능:**
- Local Variables 섹션
- Global Variables 섹션
- Closure Variables 섹션
- 변수 타입 표시 (string, number, object 등)
- 변수 값 인라인 편집
- 복잡한 객체 트리 탐색
- 배열/객체 펼치기/접기
- 변수 값 변경 하이라이트
- 변수 정렬 (이름순, 타입순)
- 변수 검색/필터링
- 변수 값 복사
- 변수를 감시 목록에 추가

### /sidebar/debug/watch-expressions.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor (표현식 편집)

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 표현식 평가
- /editor/intellisense/autocomplete-popup.tsx - 자동완성

**제어 관계:**
- **제어하는 기능:** 사용자 정의 표현식 관리, 실시간 평가
- **제어되는 기능:** 디버거 상태, 사용자 표현식 입력

**상세 설명:**
사용자가 정의한 표현식을 실시간으로 평가하여 결과를 표시하는 감시창입니다.

**세부 기능:**
- 감시 표현식 추가/제거
- 표현식 실시간 평가
- 표현식 결과 표시
- 표현식 편집 (더블클릭)
- 표현식 자동완성 지원
- 표현식 히스토리
- 표현식 그룹화
- 표현식 활성화/비활성화
- 복잡한 표현식 지원 (함수 호출 등)
- 표현식 오류 표시
- 표현식 결과 복사
- 표현식 내보내기/가져오기

### /sidebar/debug/call-stack.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 호출 스택 정보
- /editor/editor-area.tsx - 스택 프레임 네비게이션

**제어 관계:**
- **제어하는 기능:** 호출 스택 표시, 스택 프레임 네비게이션
- **제어되는 기능:** 디버거 일시정지 상태, 현재 실행 위치

**상세 설명:**
현재 호출 스택을 표시하고 각 스택 프레임으로의 네비게이션을 제공합니다.

**세부 기능:**
- 호출 스택 프레임 목록
- 현재 프레임 하이라이트
- 함수명 및 파일 위치 표시
- 스택 프레임 클릭 네비게이션
- 스택 깊이 표시
- 재귀 호출 감지 및 표시
- 외부 라이브러리 코드 숨김 옵션
- 스택 프레임별 변수 스코프 전환
- 가상화된 스택 목록 (깊은 스택 처리)
- 스택 프레임 복사
- 스택 트레이스 내보내기

### /sidebar/debug/breakpoints-view.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor (조건 편집)

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 중단점 관리
- /editor/editor-area.tsx - 중단점 표시

**제어 관계:**
- **제어하는 기능:** 중단점 목록 관리, 중단점 설정/해제
- **제어되는 기능:** 에디터 중단점 변경, 디버거 중단점 이벤트

**상세 설명:**
모든 중단점을 중앙에서 관리하고 고급 중단점 옵션을 제공합니다.

**세부 기능:**
- 전체 중단점 목록 표시
- 중단점 활성화/비활성화 토글
- 조건부 중단점 편집
- 로그 포인트 메시지 편집
- 중단점 히트 카운트 설정
- 중단점 그룹화 (파일별)
- 중단점 검색/필터링
- 모든 중단점 활성화/비활성화
- 모든 중단점 제거
- 중단점 내보내기/가져오기
- 중단점 히트 통계
- 예외 중단점 설정

## /sidebar/extensions/

### /sidebar/extensions/extensions-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tanstack/react-query ^4.24.6
- semver ^7.3.8

**참조 관계 (References):**
- /extensions/extension-manager.tsx - 확장 관리
- /extensions/marketplace-client.tsx - 마켓플레이스 연동
- /sidebar/extensions/extension-item.tsx - 확장 항목

**제어 관계:**
- **제어하는 기능:** 확장 검색/설치/관리, 마켓플레이스 연동
- **제어되는 기능:** 확장 상태 변경, 마켓플레이스 응답

**상세 설명:**
VS Code 확장 생태계의 완전한 관리 인터페이스를 제공합니다.

**세부 기능:**
- 확장 검색 및 필터링
- 확장 설치/제거/업데이트
- 확장 활성화/비활성화
- 인기 확장 추천
- 워크스페이스 추천 확장
- 확장 카테고리 필터
- 확장 평점 및 리뷰 표시
- 확장 의존성 관리
- 확장 설정 페이지 연동
- 확장 업데이트 알림
- 확장 백업/복원
- 개발자별 확장 그룹화

### /sidebar/extensions/extension-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- markdown-to-jsx ^7.1.8

**참조 관계 (References):**
- /extensions/extension-manager.tsx - 확장 작업 실행
- /themes/icon-theme.tsx - 확장 아이콘

**제어 관계:**
- **제어하는 기능:** 개별 확장 정보 표시, 확장 작업 버튼
- **제어되는 기능:** 확장 상태 변경, 사용자 인터랙션

**상세 설명:**
개별 확장의 상세 정보와 관리 기능을 제공하는 컴포넌트입니다.

**세부 기능:**
- 확장 아이콘 및 이름 표시
- 확장 설명 (마크다운 지원)
- 버전 정보 및 업데이트 상태
- 설치/제거/업데이트 버튼
- 활성화/비활성화 토글
- 확장 평점 (별점) 표시
- 다운로드 수 표시
- 확장 설정 버튼
- 확장 상세 페이지 링크
- 확장 의존성 표시
- 확장 권한 정보
- 확장 설치 진행률

### /sidebar/extensions/extension-search.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- fuse.js ^6.6.2

**참조 관계 (References):**
- /extensions/marketplace-client.tsx - 검색 API
- /utils/debounce.tsx - 검색 디바운싱

**제어 관계:**
- **제어하는 기능:** 확장 검색, 필터링, 정렬
- **제어되는 기능:** 사용자 검색 쿼리, 필터 선택

**상세 설명:**
확장 마켓플레이스에서 원하는 확장을 효율적으로 찾을 수 있는 검색 기능을 제공합니다.

**세부 기능:**
- 텍스트 기반 확장 검색
- 카테고리 필터 (Theme, Language, Debugger 등)
- 정렬 옵션 (인기순, 평점순, 최신순)
- 태그 기반 필터링
- 퍼지 검색 지원
- 검색 히스토리
- 고급 검색 옵션
- 검색 결과 하이라이팅
- 검색어 자동완성
- 추천 검색어
- 검색 결과 통계
- 검색 필터 프리셋

### /sidebar/extensions/installed-extensions.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /extensions/extension-manager.tsx - 설치된 확장 정보
- /sidebar/extensions/extension-item.tsx - 확장 항목 표시

**제어 관계:**
- **제어하는 기능:** 설치된 확장 목록 표시, 확장 관리
- **제어되는 기능:** 확장 설치/제거 이벤트

**상세 설명:**
현재 설치된 모든 확장을 관리하고 상태를 모니터링합니다.

**세부 기능:**
- 설치된 확장 목록 표시
- 활성화/비활성화된 확장 구분
- 확장 업데이트 가능 여부 표시
- 확장 의존성 확인
- 확장 그룹화 (활성화됨, 비활성화됨)
- 확장 정렬 (이름순, 설치일순)
- 확장 일괄 업데이트
- 문제가 있는 확장 표시
- 확장 리로드 기능
- 확장 백업 생성
- 확장 설정 바로가기
- 개발 중인 확장 구분 표시

### /sidebar/extensions/recommended-extensions.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tanstack/react-query ^4.24.6

**참조 관계 (References):**
- /workspace/workspace-manager.tsx - 워크스페이스 정보
- /extensions/marketplace-client.tsx - 추천 API

**제어 관계:**
- **제어하는 기능:** 추천 확장 표시, 개인화된 추천
- **제어되는 기능:** 워크스페이스 변경, 사용 패턴 분석

**상세 설명:**
사용자의 워크스페이스와 사용 패턴을 기반으로 관련 확장을 추천합니다.

**세부 기능:**
- 워크스페이스 기반 추천 (.vscode/extensions.json)
- 파일 타입 기반 추천
- 인기 확장 추천
- 개인화된 추천 (사용 히스토리 기반)
- 팀 공유 추천 확장
- 카테고리별 추천
- 추천 이유 설명
- 추천 확장 무시 기능
- 추천 피드백 수집
- 추천 히스토리
- 계절별/이벤트 추천
- 추천 알림 설정

## /editor

### /editor/editor-group-container.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-split-pane ^0.1.92
- CSS Grid Layout

**참조 관계 (References):**
- /editor/editor-group.tsx - 개별 에디터 그룹들
- /state/editor-state.tsx - 에디터 레이아웃 상태
- /window/main-window.tsx - 윈도우 크기 정보

**제어 관계:**
- **제어하는 기능:** 에디터 그룹 분할, 레이아웃 관리, 그룹 간 탭 이동
- **제어되는 기능:** 사용자 분할 요청, 탭 드래그앤드롭

**상세 설명:**
여러 에디터 그룹을 수평/수직으로 분할하여 배치하고 관리하는 최상위 컨테이너입니다.

**세부 기능:**
- 에디터 그룹 수평/수직 분할
- 분할 비율 조정 (드래그 리사이징)
- 에디터 그룹 간 탭 이동 (드래그앤드롭)
- 그룹 레이아웃 전환 (가로/세로)
- 빈 그룹 자동 제거
- 그룹 최대화/최소화
- 그룹별 독립적 줌 레벨
- 그룹 포커스 관리
- 키보드 그룹 네비게이션 (Ctrl+1, Ctrl+2 등)
- 그룹 레이아웃 저장/복원
- 반응형 레이아웃 (작은 화면에서 자동 스택)

### /editor/editor-group.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /editor/tab-bar.tsx - 탭 바
- /editor/editor-area.tsx - 에디터 영역
- /editor/breadcrumb.tsx - 브래드크럼
- /state/editor-state.tsx - 에디터 상태

**제어 관계:**
- **제어하는 기능:** 그룹 내 탭 관리, 활성 에디터 관리
- **제어되는 기능:** 탭 전환 요청, 파일 열기 요청

**상세 설명:**
하나의 에디터 그룹을 구성하는 탭 바와 에디터 영역을 관리합니다.

**세부 기능:**
- 탭 바와 에디터 영역 연동
- 활성 탭 상태 관리
- 탭 전환 애니메이션
- 에디터별 상태 보존 (커서 위치, 스크롤 위치)
- 탭 히스토리 관리 (뒤로/앞으로)
- 그룹 내 탭 순서 변경
- 빈 그룹 시 웰컴 화면 표시
- 에디터 포커스 관리
- 키보드 탭 네비게이션
- 탭 미리보기 기능
- 그룹별 설정 적용

### /editor/tab-bar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @dnd-kit/core ^6.0.8
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /editor/tab-item.tsx - 개별 탭들
- /themes/icon-theme.tsx - 파일 아이콘
- /menu/context-menu.tsx - 탭 컨텍스트 메뉴

**제어 관계:**
- **제어하는 기능:** 탭 표시, 탭 순서 관리, 탭 스크롤
- **제어되는 기능:** 탭 드래그앤드롭, 탭 클릭 이벤트

**상세 설명:**
열린 파일들을 탭으로 표시하고 탭 간 전환과 관리 기능을 제공합니다.

**세부 기능:**
- 스크롤 가능한 탭 목록
- 탭 드래그앤드롭 재정렬
- 탭 그룹 간 이동
- 탭 오버플로우 처리 (더보기 버튼)
- 활성 탭 하이라이트
- 탭 미리보기 (호버)
- 탭 더블클릭으로 고정
- 탭 우클릭 컨텍스트 메뉴
- 탭 키보드 네비게이션 (Ctrl+Tab)
- 탭 크기 자동 조절
- 고정된 탭 구분 표시
- 새 탭 버튼

### /editor/tab-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /themes/icon-theme.tsx - 파일 타입 아이콘
- /git/git-service.tsx - Git 상태 정보
- /utils/file-system.tsx - 파일 정보

**제어 관계:**
- **제어하는 기능:** 개별 탭 표시, 탭 상태 표시, 탭 닫기
- **제어되는 기능:** 파일 수정 상태, Git 상태 변경

**상세 설명:**
개별 탭을 표현하며 파일 상태와 사용자 인터랙션을 처리합니다.

**세부 기능:**
- 파일 타입별 아이콘 표시
- 파일명 표시 (경로 중복 시 구분자 추가)
- 수정 상태 표시 (● 점 또는 M 표시)
- Git 상태 색상 표시
- 탭 닫기 버튼 (X)
- 탭 클릭으로 활성화
- 중간 클릭으로 닫기
- 탭 더블클릭으로 고정/고정 해제
- 임시 탭 구분 표시 (이탤릭)
- 읽기 전용 파일 표시
- 탭 툴팁 (전체 파일 경로)
- 접근성 라벨 제공

### /editor/editor-area.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @monaco-editor/react ^4.4.6
- monaco-editor ^0.34.1

**참조 관계 (References):**
- /editor/minimap.tsx - 미니맵
- /editor/find-replace/ - 찾기/바꾸기
- /language-support/ - 언어 지원 기능들
- /themes/syntax-highlighting.tsx - 구문 강조

**제어 관계:**
- **제어하는 기능:** 텍스트 편집, 코드 인텔리센스, 커서 관리
- **제어되는 기능:** 파일 내용 변경, 사용자 텍스트 입력

**상세 설명:**
Monaco Editor를 기반으로 한 핵심 텍스트 편집기로, VS Code의 모든 편집 기능을 제공합니다.

**세부 기능:**
- 다중 커서 지원
- 구문 강조 (100+ 언어)
- 코드 자동완성 (IntelliSense)
- 에러/경고 표시 (스퀴글)
- 코드 접기/펼치기
- 들여쓰기 가이드 표시
- 줄 번호 표시
- 공백 문자 시각화
- 단어 강조 표시
- 브래킷 매칭
- 자동 들여쓰기
- 스마트 선택
- 열 편집 모드
- Emmet 지원
- 코드 포맷팅
- 리팩토링 지원

### /editor/minimap.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Canvas API

**참조 관계 (References):**
- /editor/editor-area.tsx - 에디터 내용 및 스크롤 위치
- /themes/color-scheme.tsx - 미니맵 색상

**제어 관계:**
- **제어하는 기능:** 파일 전체 미니어처 표시, 스크롤 네비게이션
- **제어되는 기능:** 에디터 스크롤 이벤트, 커서 위치 변경

**상세 설명:**
파일의 전체 구조를 축소하여 표시하고 빠른 네비게이션을 제공하는 미니맵입니다.

**세부 기능:**
- 코드 전체 미니어처 표시
- 현재 뷰포트 하이라이트
- 클릭/드래그로 스크롤 네비게이션
- 마우스 호버 시 확대 미리보기
- 검색 결과 표시
- 에러/경고 위치 표시
- Git 변경사항 표시
- 미니맵 크기 조절
- 미니맵 숨김/표시 토글
- 성능 최적화 (대용량 파일)
- 접근성 지원 (스크린 리더)

### /editor/breadcrumb.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Language Server Protocol Client

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 심볼 정보
- /workspace/workspace-manager.tsx - 파일 경로 정보
- /command-palette/quick-open.tsx - 심볼 네비게이션

**제어 관계:**
- **제어하는 기능:** 파일 경로 및 심볼 경로 표시, 네비게이션 메뉴
- **제어되는 기능:** 에디터 커서 위치, 파일 변경

**상세 설명:**
현재 파일의 경로와 커서 위치의 심볼 계층을 표시하여 컨텍스트 정보를 제공합니다.

**세부 기능:**
- 파일 경로 브래드크럼 표시
- 현재 심볼 계층 표시 (클래스 > 메서드 > 로컬 변수)
- 각 경로 요소 클릭 네비게이션
- 드롭다운으로 형제 요소 표시
- 심볼 아이콘 표시
- 파일 타입별 아이콘
- 브래드크럼 오버플로우 처리
- 키보드 네비게이션 지원
- 브래드크럼 컨텍스트 메뉴
- 브래드크럼 복사 기능
- 상대 경로 표시 옵션

### /editor/editor-decorations.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor API

**참조 관계 (References):**
- /editor/editor-area.tsx - 에디터 인스턴스
- /language-support/diagnostics.tsx - 진단 정보
- /git/git-service.tsx - Git 변경사항

**제어 관계:**
- **제어하는 기능:** 에디터 장식 요소 추가/제거, 시각적 표시
- **제어되는 기능:** 언어 서버 진단, Git 상태 변경

**상세 설명:**
에디터에 다양한 시각적 장식을 추가하여 코드 상태와 추가 정보를 표시합니다.

**세부 기능:**
- 줄 번호 표시/숨김
- 접기 마커 (코드 블록)
- 에러/경고 스퀴글 (물결선)
- Git 거터 표시 (추가/수정/삭제 줄)
- 중단점 거터
- 현재 줄 하이라이트
- 선택 영역 하이라이트
- 찾기 결과 하이라이트
- 동일 단어 강조
- 들여쓰기 가이드
- 공백 문자 표시
- 탭 크기 시각화
- 줄 끝 문자 표시
- 사용자 정의 장식 API

## /editor/intellisense/

### /editor/intellisense/autocomplete-popup.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @floating-ui/react ^0.19.2
- Monaco Editor API

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 완성 항목 요청
- /language-support/code-completion.tsx - 완성 엔진
- /themes/icon-theme.tsx - 완성 항목 아이콘

**제어 관계:**
- **제어하는 기능:** 자동완성 제안 표시, 제안 선택/적용
- **제어되는 기능:** 에디터 타이핑 이벤트, 언어 서버 응답

**상세 설명:**
코드 작성 중 자동완성 제안을 팝업으로 표시하고 사용자 선택을 처리합니다.

**세부 기능:**
- 타이핑 중 자동 트리거
- 키워드, 변수, 함수, 클래스 제안
- 스니펫 확장
- 제안 항목 타입별 아이콘 (method, field, class 등)
- 제안 상세 정보 표시 (문서, 타입 정보)
- 키보드 네비게이션 (위/아래 화살표)
- 탭/엔터로 제안 적용
- 필터링 및 정렬 (관련성 순)
- 제안 미리보기
- 추가 편집 지원 (import 자동 추가)
- 커스텀 제안 제공자 지원
- 성능 최적화 (가상화)

### /editor/intellisense/hover-tooltip.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @floating-ui/react ^0.19.2
- markdown-to-jsx ^7.1.8

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 호버 정보 요청
- /themes/syntax-highlighting.tsx - 코드 하이라이팅

**제어 관계:**
- **제어하는 기능:** 호버 정보 표시, 툴팁 위치 계산
- **제어되는 기능:** 마우스 호버 이벤트, 언어 서버 응답

**상세 설명:**
마우스 호버 시 심볼의 상세 정보를 툴팁으로 표시합니다.

**세부 기능:**
- 마우스 호버 시 자동 표시
- 타입 정보 표시
- 문서 주석 렌더링 (마크다운 지원)
- 함수 시그니처 표시
- 코드 예제 하이라이팅
- 링크 클릭 지원 (Go to Definition)
- 툴팁 크기 자동 조정
- 화면 경계 인식 위치 조정
- 키보드로 툴팁 열기 (Ctrl+K Ctrl+I)
- 툴팁 고정 기능
- 다중 호버 정보 처리
- 호버 지연 시간 설정

### /editor/intellisense/signature-help.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @floating-ui/react ^0.19.2

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 시그니처 정보
- /editor/editor-area.tsx - 커서 위치 추적

**제어 관계:**
- **제어하는 기능:** 함수 시그니처 표시, 매개변수 하이라이트
- **제어되는 기능:** 함수 호출 타이핑, 커서 위치 변경

**상세 설명:**
함수나 메서드 호출 시 매개변수 정보를 실시간으로 표시합니다.

**세부 기능:**
- 함수 호출 시 자동 트리거 (괄호 입력)
- 매개변수 리스트 표시
- 현재 매개변수 하이라이트
- 오버로드된 함수 다중 시그니처 지원
- 화살표 키로 오버로드 전환
- 매개변수 설명 표시
- 필수/선택 매개변수 구분
- 기본값 정보 표시
- 제네릭 타입 매개변수 지원
- 키보드 단축키 지원 (Ctrl+Shift+Space)
- 자동 닫기 (매개변수 목록 완성 시)

### /editor/intellisense/error-squiggles.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Decorations API

**참조 관계 (References):**
- /language-support/diagnostics.tsx - 진단 정보
- /themes/color-scheme.tsx - 에러 색상 정의

**제어 관계:**
- **제어하는 기능:** 에러/경고 시각화, 문제점 표시
- **제어되는 기능:** 언어 서버 진단 결과

**상세 설명:**
코드의 오류, 경고, 정보 메시지를 시각적으로 표시합니다.

**세부 기능:**
- 에러 스퀴글 (빨간 물결선)
- 경고 스퀴글 (노란 물결선)
- 정보 스퀴글 (파란 물결선)
- 힌트 스퀴글 (회색 점선)
- 스퀴글 호버 시 메시지 표시
- 문제점 수정 제안 표시
- 빠른 수정 라이트 불 아이콘
- 진단 심각도별 색상 구분
- 문제점 범위 정확한 표시
- 실시간 진단 업데이트
- 문제점 필터링 옵션
- 접근성 지원 (스크린 리더)

## /editor/find-replace/

### /editor/find-replace/find-widget.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8
- Monaco Editor Find API

**참조 관계 (References):**
- /editor/find-replace/find-input.tsx - 찾기 입력
- /editor/find-replace/replace-input.tsx - 바꾸기 입력
- /editor/editor-area.tsx - 에디터 검색 기능

**제어 관계:**
- **제어하는 기능:** 에디터 내 찾기/바꾸기 UI, 검색 실행
- **제어되는 기능:** 키보드 단축키 (Ctrl+F, Ctrl+H), 검색 결과

**상세 설명:**
에디터 내에서 텍스트 찾기와 바꾸기 기능을 제공하는 위젯입니다.

**세부 기능:**
- 찾기 위젯 표시/숨김 (Ctrl+F)
- 바꾸기 위젯 표시/숨김 (Ctrl+H)
- 위젯 크기 조정
- 에디터 상단 고정 위치
- 찾기/바꾸기 모드 전환
- 위젯 외부 클릭 시 자동 숨김
- 에스케이프 키로 닫기
- 현재 선택 텍스트 자동 입력
- 위젯 애니메이션 효과
- 반응형 레이아웃
- 접근성 역할 지원

### /editor/find-replace/find-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Find Controller

**참조 관계 (References):**
- /editor/editor-area.tsx - 검색 실행
- /utils/regex-validator.tsx - 정규식 유효성 검사

**제어 관계:**
- **제어하는 기능:** 검색어 입력, 검색 옵션, 검색 실행
- **제어되는 기능:** 사용자 입력, 검색 결과 피드백

**상세 설명:**
찾기 기능의 검색어 입력과 검색 옵션을 제어합니다.

**세부 기능:**
- 검색어 입력 필드
- 이전/다음 찾기 버튼 (↑/↓)
- 정규식 토글 버튼 (.*)
- 대소문자 구분 토글 (Aa)
- 전체 단어 일치 토글 (Ab)
- 선택 영역 내 검색 토글
- 검색 결과 카운트 표시 (1 of 3)
- 검색어 히스토리 (위/아래 화살표)
- 검색어 유효성 표시 (정규식 오류)
- 자동 검색 (타이핑 중)
- 엔터로 다음 찾기
- Shift+엔터로 이전 찾기

### /editor/find-replace/replace-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Replace API

**참조 관계 (References):**
- /editor/find-replace/find-input.tsx - 검색어 연동
- /editor/editor-area.tsx - 바꾸기 실행

**제어 관계:**
- **제어하는 기능:** 바꾸기 텍스트 입력, 바꾸기 실행
- **제어되는 기능:** 사용자 입력, 찾기 상태

**상세 설명:**
바꾸기 기능의 대체 텍스트 입력과 바꾸기 작업을 담당합니다.

**세부 기능:**
- 바꾸기 텍스트 입력 필드
- 현재 일치 항목 바꾸기 버튼
- 전체 바꾸기 버튼
- 바꾸기 텍스트 히스토리
- 정규식 캡처 그룹 지원 ($1, $2)
- 바꾸기 미리보기
- 바꾸기 확인 다이얼로그
- 바꾸기 실행 취소 지원
- 바꾸기 진행률 표시
- 바꾸기 키보드 단축키 (Ctrl+Alt+Enter)
- 바꾸기 결과 통계 표시

## /editor/diff-editor/

### /editor/diff-editor/diff-editor.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor ^0.34.1
- diff ^5.1.0

**참조 관계 (References):**
- /editor/diff-editor/diff-gutter.tsx - 차이점 거터
- /editor/diff-editor/diff-decorations.tsx - 차이점 장식
- /git/git-diff.tsx - Git 차이점 데이터

**제어 관계:**
- **제어하는 기능:** 두 파일 비교 표시, 차이점 네비게이션
- **제어되는 기능:** 파일 변경 이벤트, 사용자 네비게이션

**상세 설명:**
두 파일의 차이점을 나란히 비교하여 표시하는 전용 에디터입니다.

**세부 기능:**
- 좌우 분할 diff 뷰
- 인라인 diff 뷰 (단일 열)
- 차이점 하이라이팅 (추가, 삭제, 수정)
- 차이점 블록 네비게이션 (F7, Shift+F7)
- 줄 단위/문자 단위 차이점 표시
- 무시 옵션 (공백, 줄바꿈, 대소문자)
- 차이점 통계 표시
- 동기화된 스크롤
- 차이점 미니맵
- 원본/수정본 편집 가능
- 변경사항 되돌리기/적용
- 차이점 접기/펼치기
- 3-way 머지 지원

### /editor/diff-editor/diff-gutter.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Gutter API

**참조 관계 (References):**
- /editor/diff-editor/diff-editor.tsx - diff 상태 정보
- /themes/color-scheme.tsx - 차이점 색상

**제어 관계:**
- **제어하는 기능:** 차이점 거터 표시, 줄 번호 매핑
- **제어되는 기능:** diff 계산 결과

**상세 설명:**
차이점을 시각적으로 표시하는 거터 영역을 관리합니다.

**세부 기능:**
- 추가된 줄 표시 (+)
- 삭제된 줄 표시 (-)
- 수정된 줄 표시 (~)
- 줄 번호 매핑 표시
- 차이점 블록 연결선
- 거터 클릭 네비게이션
- 차이점 개수 표시
- 거터 색상 코딩
- 접힌 차이점 표시
- 거터 호버 툴팁
- 접근성 라벨 제공

### /editor/diff-editor/diff-decorations.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Decorations API

**참조 관계 (References):**
- /editor/diff-editor/diff-editor.tsx - 차이점 데이터
- /themes/color-scheme.tsx - 장식 색상

**제어 관계:**
- **제어하는 기능:** 차이점 영역 하이라이팅, 시각적 장식
- **제어되는 기능:** diff 상태 변경

**상세 설명:**
차이점이 있는 텍스트 영역에 시각적 장식을 추가합니다.

**세부 기능:**
- 추가/삭제/수정 영역 배경색
- 문자 단위 차이점 하이라이팅
- 차이점 경계선 표시
- 빈 줄 처리 (삭제된 줄 표시)
- 차이점 애니메이션 효과
- 인라인 차이점 표시
- 차이점 오버레이 정보
- 마진 영역 장식
- 차이점 요약 표시
- 커스텀 차이점 스타일
- 차이점 범위 선택 지원

## /panel

### /panel/panel-container.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-split-pane ^0.1.92

**참조 관계 (References):**
- /panel/panel-tabs.tsx - 패널 탭 바
- /panel/terminal/ ~ /panel/problems/ - 모든 패널들
- /state/global-state.tsx - 패널 상태

**제어 관계:**
- **제어하는 기능:** 패널 전환, 패널 크기 조절, 패널 표시/숨김
- **제어되는 기능:** 패널 탭 선택, 사용자 크기 조절

**상세 설명:**
하단 패널 영역의 최상위 컨테이너로서 여러 패널들을 통합 관리합니다.

**세부 기능:**
- 패널 영역 크기 조절 (드래그 리사이징)
- 패널 표시/숨김 토글 (Ctrl+J)
- 패널 최대화/최소화
- 패널 간 전환 애니메이션
- 패널별 상태 보존
- 키보드 패널 네비게이션
- 패널 레이아웃 저장/복원
- 반응형 패널 크기 조절
- 패널 오버플로우 처리
- 패널 드래그앤드롭 재정렬

### /panel/panel-tabs.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /panel/terminal/ ~ /panel/problems/ - 각 패널들
- /themes/icon-theme.tsx - 패널 아이콘

**제어 관계:**
- **제어하는 기능:** 패널 탭 표시, 탭 전환, 패널 관리 버튼
- **제어되는 기능:** 사용자 탭 클릭, 키보드 단축키

**상세 설명:**
패널 간 전환을 위한 탭 바와 패널 관리 기능을 제공합니다.

**세부 기능:**
- 패널 탭 목록 표시
- 활성 패널 하이라이트
- 패널 아이콘 및 이름 표시
- 패널 알림 배지 (에러 수, 터미널 수 등)
- 패널 닫기 버튼
- 새 패널 생성 버튼 (터미널 등)
- 패널 설정 드롭다운
- 패널 전환 키보드 단축키
- 패널 컨텍스트 메뉴
- 패널 드래그앤드롭 재정렬
- 오버플로우된 탭 처리

## /panel/terminal/

### /panel/terminal/terminal-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- xterm ^5.1.0
- node-pty ^0.10.1
- @xterm/addon-fit ^0.7.0

**참조 관계 (References):**
- /panel/terminal/terminal-instance.tsx - 터미널 인스턴스들
- /panel/terminal/terminal-tabs.tsx - 터미널 탭 관리
- /utils/shell-detection.tsx - 셸 감지

**제어 관계:**
- **제어하는 기능:** 터미널 세션 관리, 터미널 레이아웃
- **제어되는 기능:** 터미널 프로세스 이벤트, 사용자 터미널 요청

**상세 설명:**
통합 터미널의 최상위 관리자로서 여러 터미널 세션을 통합 관리합니다.

**세부 기능:**
- 다중 터미널 세션 관리
- 터미널 분할 (수평/수직)
- 터미널 탭 그룹화
- 터미널 프로필 관리
- 기본 셸 설정
- 터미널 작업 디렉토리 관리
- 터미널 환경 변수 설정
- 터미널 색상 테마 적용
- 터미널 폰트 설정
- 터미널 히스토리 관리
- 터미널 세션 복원
- 터미널 성능 모니터링

### /panel/terminal/terminal-instance.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- xterm ^5.1.0
- @xterm/addon-web-links ^0.8.0
- @xterm/addon-search ^0.12.0

**참조 관계 (References):**
- node-pty (백엔드 프로세스)
- /themes/color-scheme.tsx - 터미널 색상 테마
- /panel/terminal/terminal-selection.tsx - 텍스트 선택

**제어 관계:**
- **제어하는 기능:** 터미널 에뮬레이션, 프로세스 통신, 사용자 입력 처리
- **제어되는 기능:** 셸 프로세스 출력, 키보드/마우스 입력

**상세 설명:**
개별 터미널 세션을 구현하는 핵심 컴포넌트로 완전한 터미널 에뮬레이션을 제공합니다.

**세부 기능:**
- ANSI/VT100 터미널 에뮬레이션
- 셸 프로세스 연결 (bash, zsh, PowerShell 등)
- 키보드 입력 처리 (Ctrl+C, Ctrl+V, 화살표 키 등)
- 마우스 지원 (클릭, 스크롤, 선택)
- 색상 지원 (256색, 트루컬러)
- 유니코드 문자 지원
- 터미널 크기 자동 조정
- 스크롤백 버퍼 관리
- 웹 링크 클릭 지원
- 터미널 내 검색 기능
- 복사/붙여넣기 지원
- 터미널 벨 지원
- 커서 깜빡임 설정
- 터미널 투명도 지원

### /panel/terminal/terminal-tabs.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc
- @dnd-kit/core ^6.0.8

**참조 관계 (References):**
- /panel/terminal/terminal-instance.tsx - 터미널 인스턴스들
- /themes/icon-theme.tsx - 터미널 아이콘

**제어 관계:**
- **제어하는 기능:** 터미널 탭 표시, 탭 전환, 터미널 생성/삭제
- **제어되는 기능:** 터미널 상태 변경, 사용자 탭 조작

**상세 설명:**
여러 터미널 세션을 탭으로 관리하고 터미널 간 전환을 제공합니다.

**세부 기능:**
- 터미널 탭 목록 표시
- 활성 터미널 하이라이트
- 터미널 이름 표시 (사용자 정의 가능)
- 터미널 아이콘 표시 (셸 타입별)
- 터미널 상태 표시 (실행 중, 종료됨)
- 새 터미널 버튼 (+)
- 터미널 분할 버튼
- 터미널 닫기 버튼 (X)
- 터미널 드래그앤드롭 재정렬
- 터미널 컨텍스트 메뉴 (우클릭)
- 터미널 키보드 단축키 (Ctrl+Shift+`)
- 터미널 그룹 관리

### /panel/terminal/terminal-selection.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- xterm Selection API

**참조 관계 (References):**
- /panel/terminal/terminal-instance.tsx - 터미널 인스턴스
- /utils/clipboard.tsx - 클립보드 작업

**제어 관계:**
- **제어하는 기능:** 터미널 텍스트 선택, 복사/붙여넣기
- **제어되는 기능:** 마우스 드래그, 키보드 선택 명령

**상세 설명:**
터미널 내에서 텍스트 선택과 클립보드 작업을 처리합니다.

**세부 기능:**
- 마우스 드래그로 텍스트 선택
- 더블클릭으로 단어 선택
- 트리플클릭으로 줄 선택
- Shift+화살표로 키보드 선택
- Ctrl+A로 전체 선택
- Ctrl+C로 선택 텍스트 복사
- Ctrl+V로 텍스트 붙여넣기
- 우클릭 컨텍스트 메뉴
- 선택 영역 하이라이팅
- 스마트 복사 (줄바꿈 처리)
- 터미널 출력 자동 복사 방지
- 선택 모드 토글

## /panel/output/

### /panel/output/output-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /panel/output/output-channels.tsx - 출력 채널 선택
- /panel/output/output-viewer.tsx - 출력 내용 표시
- /language-support/language-server-client.tsx - 언어 서버 로그

**제어 관계:**
- **제어하는 기능:** 출력 채널 관리, 로그 표시, 출력 필터링
- **제어되는 기능:** 확장/언어서버 출력, 빌드 도구 출력

**상세 설명:**
다양한 소스로부터의 출력과 로그를 중앙에서 관리하고 표시합니다.

**세부 기능:**
- 다중 출력 채널 지원
- 실시간 로그 스트리밍
- 출력 필터링 및 검색
- 로그 레벨별 색상 표시
- 출력 내용 복사/저장
- 출력 채널 자동 전환
- 출력 히스토리 관리
- 출력 내용 링크 클릭 지원
- 타임스탬프 표시 옵션
- 출력 내용 줄바꿈 설정
- 출력 버퍼 크기 관리
- 성능 최적화 (가상화 스크롤)

### /panel/output/output-channels.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @headlessui/react ^1.7.14

**참조 관계 (References):**
- /extensions/extension-manager.tsx - 확장 출력 채널
- /language-support/language-server-client.tsx - 언어 서버 채널

**제어 관계:**
- **제어하는 기능:** 출력 채널 선택, 채널 목록 관리
- **제어되는 기능:** 새로운 채널 등록, 채널 활성화 요청

**상세 설명:**
다양한 출력 소스를 채널로 분류하고 선택할 수 있는 드롭다운을 제공합니다.

**세부 기능:**
- 출력 채널 드롭다운 목록
- 채널 이름 및 설명 표시
- 활성 채널 표시
- 새로운 출력이 있는 채널 표시
- 채널 검색/필터링
- 채널 즐겨찾기
- 채널 그룹화 (확장별, 타입별)
- 채널 설정 옵션
- 채널 출력 통계
- 채널 클리어 기능
- 채널 내보내기/가져오기

### /panel/output/output-viewer.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3
- ansi-to-react ^6.1.6

**참조 관계 (References):**
- /themes/syntax-highlighting.tsx - 로그 구문 강조
- /panel/output/output-channels.tsx - 선택된 채널

**제어 관계:**
- **제어하는 기능:** 출력 내용 렌더링, 스크롤 관리, 검색
- **제어되는 기능:** 출력 데이터 스트림, 사용자 스크롤

**상세 설명:**
선택된 채널의 출력 내용을 효율적으로 렌더링하고 표시합니다.

**세부 기능:**
- 가상화된 로그 출력 (대용량 처리)
- ANSI 색상 코드 렌더링
- 로그 레벨별 시각적 구분
- 자동 스크롤 (최신 출력 추적)
- 출력 내용 검색 및 하이라이팅
- 줄 번호 표시 옵션
- 타임스탬프 표시 옵션
- 출력 내용 복사/선택
- 줄바꿈 설정 (wrap/no-wrap)
- 폰트 크기 조절
- 링크 자동 감지 및 클릭
- 출력 내용 필터링

## /panel/debug-console/

### /panel/debug-console/debug-console.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor ^0.34.1 (표현식 편집)

**참조 관계 (References):**
- /panel/debug-console/console-input.tsx - 콘솔 입력
- /panel/debug-console/console-output.tsx - 콘솔 출력
- /api/debug-adapter-protocol.tsx - 디버그 어댑터

**제어 관계:**
- **제어하는 기능:** 디버그 세션 중 표현식 실행, 로그 출력 관리
- **제어되는 기능:** 디버거 상태, 디버그 출력 이벤트

**상세 설명:**
디버깅 중 표현식을 실행하고 디버그 출력을 확인할 수 있는 대화형 콘솔입니다.

**세부 기능:**
- 디버그 세션 중 표현식 실행
- 변수 값 출력 및 조회
- 함수 호출 실행
- 디버그 로그 출력 표시
- 콘솔 명령어 히스토리
- 자동완성 지원 (변수, 함수명)
- 다중 디버그 세션 지원
- 콘솔 출력 필터링
- 출력 색상 코딩
- 콘솔 클리어 기능
- 출력 내용 복사
- 콘솔 설정 관리

### /panel/debug-console/console-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor (인라인 편집기)

**참조 관계 (References):**
- /api/debug-adapter-protocol.tsx - 표현식 평가 요청
- /language-support/code-completion.tsx - 자동완성

**제어 관계:**
- **제어하는 기능:** 사용자 표현식 입력, 자동완성, 명령 실행
- **제어되는 기능:** 디버거 컨텍스트, 키보드 입력

**상세 설명:**
디버그 콘솔에서 표현식과 명령을 입력받는 인터페이스입니다.

**세부 기능:**
- 표현식 입력 필드
- 구문 강조 지원
- 자동완성 팝업 (변수, 함수, 속성)
- 명령어 히스토리 (위/아래 화살표)
- 엔터로 명령 실행
- Shift+엔터로 줄바꿈
- 괄호 자동 완성
- 표현식 유효성 검사
- 디버그 명령어 지원 (.help, .clear 등)
- 다중 줄 표현식 지원
- 입력 컨텍스트 인식 (현재 스택 프레임)

### /panel/debug-console/console-output.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-json-tree ^0.17.0

**참조 관계 (References):**
- /utils/object-inspector.tsx - 객체 탐색기
- /themes/syntax-highlighting.tsx - 출력 강조

**제어 관계:**
- **제어하는 기능:** 디버그 출력 표시, 객체 확장/축소
- **제어되는 기능:** 디버그 어댑터 출력, 표현식 실행 결과

**상세 설명:**
디버그 세션의 출력과 표현식 실행 결과를 표시합니다.

**세부 기능:**
- 표현식 실행 결과 표시
- 객체/배열 트리 탐색
- 로그 메시지 출력 (console.log 등)
- 에러 메시지 표시
- 출력 타입별 색상 구분
- 출력 내용 복사
- 출력 링크 클릭 지원
- 큰 객체 지연 로딩
- 출력 내용 검색
- 출력 필터링 (에러만, 로그만)
- 타임스탬프 표시
- 출력 그룹화

## /panel/problems/

### /panel/problems/problems-panel.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /panel/problems/problem-item.tsx - 개별 문제점 항목
- /panel/problems/problems-filter.tsx - 문제점 필터
- /language-support/diagnostics.tsx - 진단 정보

**제어 관계:**
- **제어하는 기능:** 문제점 목록 표시, 문제점 네비게이션, 필터링
- **제어되는 기능:** 언어 서버 진단 결과, 사용자 필터 설정

**상세 설명:**
워크스페이스 전체의 오류, 경고, 정보 메시지를 통합 관리하고 표시합니다.

**세부 기능:**
- 모든 문제점 통합 표시
- 심각도별 그룹화 (에러, 경고, 정보)
- 파일별 그룹화 옵션
- 문제점 개수 통계 표시
- 문제점 클릭으로 파일 열기
- 문제점 정렬 (심각도, 파일, 줄 번호)
- 문제점 검색 및 필터링
- 문제점 자동 새로고침
- 빠른 수정 제안 표시
- 문제점 내보내기
- 문제점 히스토리 추적
- 성능 최적화 (가상화)

### /panel/problems/problem-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /editor/editor-area.tsx - 문제점 위치로 이동
- /themes/icon-theme.tsx - 심각도별 아이콘

**제어 관계:**
- **제어하는 기능:** 개별 문제점 표시, 위치 네비게이션
- **제어되는 기능:** 문제점 상태 변경, 사용자 클릭

**상세 설명:**
개별 문제점을 표시하고 해당 위치로의 네비게이션을 제공합니다.

**세부 기능:**
- 심각도 아이콘 표시 (❌, ⚠️, ℹ️)
- 문제점 메시지 표시
- 파일 경로 및 줄 번호 표시
- 문제점 소스 표시 (언어 서버명)
- 클릭 시 해당 위치로 이동
- 문제점 메시지 복사
- 빠른 수정 라이트 불 아이콘
- 문제점 상세 정보 툴팁
- 관련 정보 표시 (related information)
- 문제점 코드 표시 (error code)
- 문제점 카테고리 표시

### /panel/problems/problems-filter.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @headlessui/react ^1.7.14

**참조 관계 (References):**
- /panel/problems/problems-panel.tsx - 필터 적용
- /workspace/workspace-manager.tsx - 파일 구조

**제어 관계:**
- **제어하는 기능:** 문제점 필터링 옵션, 검색 조건
- **제어되는 기능:** 사용자 필터 선택

**상세 설명:**
문제점을 다양한 기준으로 필터링하고 검색할 수 있는 옵션을 제공합니다.

**세부 기능:**
- 심각도별 필터 (에러, 경고, 정보)
- 파일별 필터링
- 폴더별 필터링
- 문제점 소스별 필터 (언어 서버별)
- 텍스트 검색 필터
- 활성 파일만 보기 옵션
- 수정 가능한 문제점만 보기
- 필터 프리셋 저장/로드
- 필터 초기화
- 필터 상태 표시
- 빠른 필터 버튼
- 고급 필터 옵션

## /status-bar

### /status-bar/status-bar.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Flexbox

**참조 관계 (References):**
- /status-bar/language-mode.tsx ~ /status-bar/notifications.tsx - 모든 상태바 항목들
- /themes/color-scheme.tsx - 상태바 색상

**제어 관계:**
- **제어하는 기능:** 상태 정보 표시, 상태바 항목 레이아웃
- **제어되는 기능:** 각 상태바 항목의 상태 변화

**상세 설명:**
화면 하단에 위치하여 에디터와 워크스페이스의 상태 정보를 표시합니다.

**세부 기능:**
- 좌측/우측 영역 분리 레이아웃
- 상태바 항목 동적 추가/제거
- 상태바 높이 자동 조정
- 상태바 숨김/표시 토글
- 항목별 우선순위 관리
- 오버플로우 처리 (작은 화면)
- 상태바 컨텍스트 메뉴
- 항목 클릭 이벤트 처리
- 상태바 테마 적용
- 접근성 역할 지원

### /status-bar/language-mode.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @headlessui/react ^1.7.14

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 언어 감지
- /editor/editor-area.tsx - 현재 파일 정보

**제어 관계:**
- **제어하는 기능:** 언어 모드 표시, 언어 선택 메뉴
- **제어되는 기능:** 파일 확장자 변경, 사용자 언어 선택

**상세 설명:**
현재 파일의 언어 모드를 표시하고 변경할 수 있는 기능을 제공합니다.

**세부 기능:**
- 현재 파일 언어 모드 표시
- 클릭 시 언어 선택 드롭다운
- 자동 언어 감지
- 언어별 아이콘 표시
- 사용자 정의 언어 모드 지원
- 언어 연결 설정
- 최근 사용한 언어 목록
- 언어 검색 기능
- 언어 설정 바로가기
- 언어 서버 상태 표시

### /status-bar/line-column.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+

**참조 관계 (References):**
- /editor/editor-area.tsx - 커서 위치 정보
- /command-palette/quick-open.tsx - 줄 이동 기능

**제어 관계:**
- **제어하는 기능:** 커서 위치 표시, 줄 이동 다이얼로그
- **제어되는 기능:** 에디터 커서 이동 이벤트

**상세 설명:**
현재 커서의 줄과 열 위치를 표시하고 특정 줄로 이동하는 기능을 제공합니다.

**세부 기능:**
- 현재 줄:열 위치 표시 (예: Ln 25, Col 12)
- 클릭 시 "Go to Line" 다이얼로그 열기
- 다중 커서 시 메인 커서 위치 표시
- 선택 영역이 있을 때 범위 표시
- 탭 문자 고려한 열 계산
- UTF-8 문자 고려한 위치 계산
- 키보드 단축키 지원 (Ctrl+G)
- 위치 정보 복사 기능
- 상대적 줄 번호 모드 지원

### /status-bar/selection-info.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+

**참조 관계 (References):**
- /editor/editor-area.tsx - 선택 영역 정보

**제어 관계:**
- **제어하는 기능:** 선택 정보 표시
- **제어되는 기능:** 에디터 선택 영역 변경

**상세 설명:**
선택된 텍스트의 통계 정보를 표시합니다.

**세부 기능:**
- 선택된 문자 수 표시
- 선택된 줄 수 표시
- 다중 선택 시 전체 통계
- 바이트 수 표시 옵션
- 단어 수 계산
- 공백 포함/제외 옵션
- 선택 모드 표시 (문자/줄/블록)
- 선택 방향 표시
- 선택 정보 툴팁
- 선택 통계 복사

### /status-bar/encoding.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- iconv-lite ^0.6.3

**참조 관계 (References):**
- /utils/file-system.tsx - 파일 인코딩 감지
- /editor/editor-area.tsx - 현재 파일

**제어 관계:**
- **제어하는 기능:** 파일 인코딩 표시, 인코딩 변경
- **제어되는 기능:** 파일 로드/저장 시 인코딩 감지

**상세 설명:**
현재 파일의 문자 인코딩을 표시하고 변경할 수 있는 기능을 제공합니다.

**세부 기능:**
- 현재 파일 인코딩 표시 (UTF-8, ASCII, ANSI 등)
- 클릭 시 인코딩 선택 메뉴
- 자동 인코딩 감지
- 인코딩 변환 기능
- BOM(Byte Order Mark) 표시
- 인코딩 오류 표시
- 지원하는 인코딩 목록
- 인코딩 변환 확인 다이얼로그
- 데이터 손실 경고
- 최근 사용한 인코딩

### /status-bar/eol.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+

**참조 관계 (References):**
- /editor/editor-area.tsx - 파일 줄 끝 문자
- /utils/file-system.tsx - 파일 시스템 감지

**제어 관계:**
- **제어하는 기능:** 줄 끝 문자 표시, EOL 변경
- **제어되는 기능:** 파일 저장 시 EOL 설정

**상세 설명:**
파일의 줄 끝 문자(End of Line)를 표시하고 변경할 수 있습니다.

**세부 기능:**
- 현재 EOL 타입 표시 (LF, CRLF, CR)
- 클릭 시 EOL 선택 메뉴
- 자동 EOL 감지
- 운영체제별 기본 EOL 설정
- 혼합된 EOL 경고
- EOL 변환 기능
- Git 설정 연동 (core.autocrlf)
- 파일별 EOL 설정
- EOL 변환 확인
- 일관성 검사

### /status-bar/git-branch.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /git/git-service.tsx - Git 브랜치 정보
- /sidebar/source-control/scm-panel.tsx - 소스 제어 패널

**제어 관계:**
- **제어하는 기능:** Git 브랜치 표시, 브랜치 전환 메뉴
- **제어되는 기능:** Git 브랜치 변경 이벤트

**상세 설명:**
현재 Git 브랜치를 표시하고 브랜치 관련 작업을 제공합니다.

**세부 기능:**
- 현재 브랜치명 표시
- Git 상태 아이콘 표시
- 클릭 시 브랜치 전환 메뉴
- Ahead/Behind 커밋 수 표시
- 브랜치 생성/삭제 옵션
- 원격 브랜치 상태
- 브랜치 동기화 상태
- 머지 충돌 표시
- 스태시 상태 표시
- Git 저장소 없을 때 숨김

### /status-bar/sync-status.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /auth/auth-service.tsx - 계정 상태
- /sync/settings-sync.tsx - 설정 동기화

**제어 관계:**
- **제어하는 기능:** 동기화 상태 표시, 동기화 제어
- **제어되는 기능:** 설정 동기화 이벤트

**상세 설명:**
설정과 확장의 클라우드 동기화 상태를 표시합니다.

**세부 기능:**
- 동기화 상태 아이콘 표시
- 동기화 진행률 표시
- 클릭 시 동기화 메뉴
- 동기화 충돌 알림
- 마지막 동기화 시간
- 동기화 오류 표시
- 수동 동기화 트리거
- 동기화 설정 바로가기
- 로그인 상태 표시
- 오프라인 모드 표시

### /status-bar/notifications.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /notification/notification-service.tsx - 알림 서비스
- /panel/problems/problems-panel.tsx - 문제점 수

**제어 관계:**
- **제어하는 기능:** 알림 배지 표시, 알림 센터 열기
- **제어되는 기능:** 새로운 알림 이벤트

**상세 설명:**
시스템 알림과 문제점 수를 배지로 표시합니다.

**세부 기능:**
- 에러/경고 개수 배지 표시
- 새 알림 표시 (벨 아이콘)
- 클릭 시 알림 센터 열기
- 심각도별 색상 구분
- 알림 개수 애니메이션
- 알림 우선순위 표시
- 알림 무음 모드
- 알림 히스토리
- 배지 사용자 정의
- 접근성 알림

## /command-palette

### /command-palette/command-palette.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @headlessui/react ^1.7.14
- fuse.js ^6.6.2

**참조 관계 (References):**
- /command-palette/command-input.tsx - 명령 입력
- /command-palette/command-list.tsx - 명령 목록
- /command-palette/quick-open.tsx - 빠른 열기
- /keyboard/keybinding-service.tsx - 키보드 단축키

**제어 관계:**
- **제어하는 기능:** 명령 검색, 명령 실행, 빠른 네비게이션
- **제어되는 기능:** 키보드 단축키 (Ctrl+Shift+P), 명령 등록

**상세 설명:**
모든 명령에 대한 중앙 집중식 접근 인터페이스를 제공합니다.

**세부 기능:**
- 모든 명령 통합 검색
- 퍼지 검색 지원
- 명령 실행 및 히스토리
- 파일/심볼 빠른 열기 모드
- 키보드 전용 네비게이션
- 명령 카테고리 구분
- 최근 사용한 명령 우선 표시
- 명령어 자동완성
- 명령 설명 및 키보드 단축키 표시
- 명령 즐겨찾기
- 워크스페이스별 명령 필터
- 확장 명령 통합

### /command-palette/command-input.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /command-palette/command-list.tsx - 검색 결과 업데이트
- /utils/debounce.tsx - 검색 디바운싱

**제어 관계:**
- **제어하는 기능:** 명령 검색어 입력, 검색 모드 전환
- **제어되는 기능:** 사용자 키보드 입력

**상세 설명:**
명령 팔레트의 검색 입력 필드로 다양한 검색 모드를 지원합니다.

**세부 기능:**
- 명령 검색 입력 필드
- 검색 모드 프리픽스 지원 (>, @, #, :)
- 실시간 검색 (타이핑 중)
- 검색어 히스토리 (위/아래 화살표)
- 검색 모드 표시 (아이콘)
- 입력 유효성 검사
- 검색어 클리어 버튼
- 키보드 단축키 처리
- 플레이스홀더 텍스트 동적 변경
- 접근성 라벨 제공

### /command-palette/command-list.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-virtualized ^9.22.3

**참조 관계 (References):**
- /command-palette/command-item.tsx - 개별 명령 항목
- /keyboard/keybinding-service.tsx - 키보드 단축키 정보

**제어 관계:**
- **제어하는 기능:** 명령 목록 표시, 선택된 명령 하이라이트
- **제어되는 기능:** 검색 결과, 키보드 네비게이션

**상세 설명:**
검색된 명령들을 리스트로 표시하고 키보드 네비게이션을 지원합니다.

**세부 기능:**
- 가상화된 명령 목록 (성능 최적화)
- 키보드 화살표 네비게이션
- 선택된 항목 하이라이트
- 명령 그룹화 (최근 사용, 추천)
- 엔터로 명령 실행
- 명령 설명 미리보기
- 스크롤 위치 자동 조정
- 빈 검색 결과 처리
- 로딩 상태 표시
- 명령 실행 피드백

### /command-palette/command-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons 라이브러리

**참조 관계 (References):**
- /keyboard/keybinding-service.tsx - 키보드 단축키
- /themes/icon-theme.tsx - 명령 아이콘

**제어 관계:**
- **제어하는 기능:** 개별 명령 정보 표시
- **제어되는 기능:** 명령 상태 변경, 선택 상태

**상세 설명:**
개별 명령을 표시하는 리스트 항목 컴포넌트입니다.

**세부 기능:**
- 명령 아이콘 표시
- 명령명 및 설명 표시
- 키보드 단축키 표시
- 검색어 하이라이팅
- 명령 카테고리 표시
- 명령 실행 가능 상태 표시
- 최근 사용한 명령 표시
- 즐겨찾기 명령 표시
- 호버 효과
- 접근성 역할 지원

### /command-palette/quick-open.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- fuse.js ^6.6.2

**참조 관계 (References):**
- /workspace/workspace-manager.tsx - 파일 목록
- /language-support/language-server-client.tsx - 심볼 정보
- /editor/editor-area.tsx - 파일 열기

**제어 관계:**
- **제어하는 기능:** 파일/심볼 빠른 검색, 네비게이션
- **제어되는 기능:** 검색 모드 전환, 사용자 검색어

**상세 설명:**
파일, 심볼, 줄 번호로의 빠른 네비게이션을 제공합니다.

**세부 기능:**
- 파일명 빠른 검색 (Ctrl+P)
- 심볼 검색 (@symbol)
- 줄 번호 이동 (:line)
- 퍼지 매칭 파일 검색
- 최근 열린 파일 우선 표시
- 파일 경로 표시
- 파일 미리보기 (호버)
- 파일 타입별 아이콘
- 검색 결과 그룹화
- 키보드 전용 네비게이션
- 검색 히스토리

## /dialogs

### /dialogs/preferences/

#### /dialogs/preferences/preferences-dialog.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @headlessui/react ^1.7.14
- react-hook-form ^7.43.1

**참조 관계 (References):**
- /dialogs/preferences/settings-tree.tsx - 설정 카테고리
- /dialogs/preferences/setting-item.tsx - 개별 설정
- /config/default-settings.json - 기본 설정값

**제어 관계:**
- **제어하는 기능:** 설정 UI 표시, 설정 저장/로드
- **제어되는 기능:** 사용자 설정 변경, 키보드 단축키 (Ctrl+,)

**상세 설명:**
모든 애플리케이션 설정을 관리하는 중앙 다이얼로그입니다.

**세부 기능:**
- 사용자/워크스페이스 설정 구분
- 설정 검색 및 필터링
- 설정 카테고리 트리
- 설정 값 실시간 미리보기
- 설정 초기화 옵션
- 설정 가져오기/내보내기
- 설정 동기화 상태 표시
- 설정 유효성 검사
- 설정 도움말 링크
- 고급 설정 모드
- JSON 편집 모드
- 설정 변경 히스토리

#### /dialogs/preferences/settings-search.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- fuse.js ^6.6.2

**참조 관계 (References):**
- /dialogs/preferences/preferences-dialog.tsx - 검색 결과 표시
- /config/default-settings.json - 설정 메타데이터

**제어 관계:**
- **제어하는 기능:** 설정 검색, 필터링
- **제어되는 기능:** 사용자 검색 쿼리

**상세 설명:**
방대한 설정 중에서 원하는 옵션을 빠르게 찾을 수 있는 검색 기능입니다.

**세부 기능:**
- 설정명 기반 검색
- 설정 설명 검색
- 태그 기반 검색
- 퍼지 매칭 지원
- 검색 결과 하이라이팅
- 검색 히스토리
- 인기 검색어 제안
- 검색 필터 (사용자/워크스페이스)
- 수정된 설정만 보기
- 검색 결과 정렬

#### /dialogs/preferences/settings-tree.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons/vsc

**참조 관계 (References):**
- /dialogs/preferences/setting-item.tsx - 설정 항목들
- /config/default-settings.json - 설정 스키마

**제어 관계:**
- **제어하는 기능:** 설정 카테고리 표시, 네비게이션
- **제어되는 기능:** 카테고리 선택, 설정 그룹 펼치기/접기

**상세 설명:**
설정을 계층적으로 분류하여 쉽게 탐색할 수 있는 트리 구조입니다.

**세부 기능:**
- 설정 카테고리 트리 표시
- 카테고리별 아이콘
- 수정된 설정 표시 (●)
- 카테고리 펼치기/접기
- 하위 카테고리 표시
- 설정 개수 표시
- 카테고리 검색
- 즐겨찾기 카테고리
- 최근 방문한 카테고리
- 키보드 네비게이션

#### /dialogs/preferences/setting-item.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hook-form ^7.43.1

**참조 관계 (References):**
- /config/default-settings.json - 설정 스키마
- /themes/color-scheme.tsx - 설정 UI 테마

**제어 관계:**
- **제어하는 기능:** 개별 설정 UI 렌더링, 값 변경 처리
- **제어되는 기능:** 사용자 설정 입력

**상세 설명:**
다양한 타입의 설정 값을 입력받는 동적 UI 컴포넌트입니다.

**세부 기능:**
- 다양한 입력 타입 지원 (텍스트, 숫자, 불린, 선택)
- 설정 설명 및 도움말 표시
- 기본값 표시 및 초기화
- 설정 유효성 검사
- 실시간 값 미리보기
- 설정 검색 하이라이팅
- 수정된 설정 표시
- 설정 복사/붙여넣기
- 조건부 설정 표시
- 설정 단위 표시 (px, ms 등)

#### /dialogs/preferences/keybindings.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /keyboard/keybinding-service.tsx - 키바인딩 관리
- /config/keybindings.json - 기본 키바인딩

**제어 관계:**
- **제어하는 기능:** 키보드 단축키 편집, 충돌 감지
- **제어되는 기능:** 사용자 키바인딩 변경

**상세 설명:**
키보드 단축키를 편집하고 관리하는 전용 인터페이스입니다.

**세부 기능:**
- 키바인딩 목록 표시
- 키바인딩 검색 (명령명, 키 조합)
- 새 키바인딩 추가
- 키바인딩 수정/삭제
- 키 충돌 감지 및 경고
- 키 조합 녹화 기능
- 기본값 복원
- 키바인딩 가져오기/내보내기
- 키바인딩 유효성 검사
- 컨텍스트별 키바인딩
- 키바인딩 히스토리

### /dialogs/about/

#### /dialogs/about/about-dialog.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Electron 버전 정보 API

**참조 관계 (References):**
- package.json - 애플리케이션 버전 정보
- /extensions/extension-manager.tsx - 설치된 확장 정보

**제어 관계:**
- **제어하는 기능:** 애플리케이션 정보 표시
- **제어되는 기능:** 사용자 다이얼로그 열기 요청

**상세 설명:**
애플리케이션의 버전, 라이선스, 시스템 정보를 표시합니다.

**세부 기능:**
- 애플리케이션 버전 표시
- 빌드 정보 (빌드 날짜, 커밋 해시)
- Electron/Node.js/Chrome 버전
- 운영체제 정보
- 메모리 사용량
- 설치된 확장 목록
- 라이선스 정보
- 개발자 정보
- 업데이트 확인 버튼
- 진단 정보 복사
- 지원 링크

### /dialogs/file-dialogs/

#### /dialogs/file-dialogs/open-file-dialog.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tauri-apps/api ^1.2.0 (파일 시스템 접근)

**참조 관계 (References):**
- /utils/file-system.tsx - 파일 시스템 유틸
- /themes/icon-theme.tsx - 파일 아이콘

**제어 관계:**
- **제어하는 기능:** 파일 브라우저 UI, 파일 선택
- **제어되는 기능:** 사용자 파일 탐색, 파일 선택

**상세 설명:**
파일을 열기 위한 크로스 플랫폼 파일 다이얼로그입니다.

**세부 기능:**
- 파일 시스템 브라우저
- 파일 타입 필터
- 다중 파일 선택
- 파일 미리보기
- 최근 위치 기억
- 즐겨찾기 위치
- 빠른 접근 바로가기
- 파일 검색
- 파일 정보 표시 (크기, 수정일)
- 숨김 파일 표시 옵션
- 키보드 네비게이션

#### /dialogs/file-dialogs/save-file-dialog.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tauri-apps/api ^1.2.0

**참조 관계 (References):**
- /utils/file-system.tsx - 파일 저장 유틸
- /editor/editor-area.tsx - 현재 파일 정보

**제어 관계:**
- **제어하는 기능:** 파일 저장 위치 선택, 파일명 입력
- **제어되는 기능:** 사용자 저장 요청

**상세 설명:**
파일을 저장하기 위한 위치와 이름을 선택하는 다이얼로그입니다.

**세부 기능:**
- 저장 위치 선택
- 파일명 입력 및 유효성 검사
- 파일 확장자 자동 추가
- 기존 파일 덮어쓰기 확인
- 파일 형식 선택
- 저장 옵션 (인코딩, EOL)
- 최근 저장 위치
- 폴더 생성 옵션
- 파일명 제안
- 저장 전 미리보기

#### /dialogs/file-dialogs/open-folder-dialog.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tauri-apps/api ^1.2.0

**참조 관계 (References):**
- /workspace/workspace-manager.tsx - 워크스페이스 로드
- /utils/file-system.tsx - 폴더 접근

**제어 관계:**
- **제어하는 기능:** 폴더 선택, 워크스페이스 열기
- **제어되는 기능:** 사용자 폴더 선택

**상세 설명:**
워크스페이스로 사용할 폴더를 선택하는 다이얼로그입니다.

**세부 기능:**
- 폴더 브라우저
- 폴더 구조 미리보기
- 최근 워크스페이스 목록
- 새 폴더 생성
- 폴더 권한 확인
- Git 저장소 감지
- 프로젝트 타입 인식
- 워크스페이스 설정 확인
- 빠른 접근 즐겨찾기
- 네트워크 드라이브 지원

## /themes

### /themes/theme-manager.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Variables API

**참조 관계 (References):**
- /themes/color-scheme.tsx - 색상 체계
- /themes/icon-theme.tsx - 아이콘 테마
- /config/themes/ - 테마 정의 파일들

**제어 관계:**
- **제어하는 기능:** 테마 전환, 색상 체계 적용, 다크/라이트 모드
- **제어되는 기능:** 사용자 테마 선택, 시스템 테마 변경

**상세 설명:**
애플리케이션의 시각적 테마를 통합 관리하는 시스템입니다.

**세부 기능:**
- 다크/라이트/고대비 테마 지원
- 시스템 테마 자동 감지
- 커스텀 테마 로드
- 테마 미리보기
- 테마 전환 애니메이션
- 색상 커스터마이징
- 테마 가져오기/내보내기
- 테마 동기화
- 컴포넌트별 테마 적용
- 테마 충돌 해결
- 접근성 고려 색상
- 테마 성능 최적화

### /themes/color-scheme.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Custom Properties

**참조 관계 (References):**
- /config/themes/ - 색상 정의 파일들
- 모든 UI 컴포넌트 (색상 적용)

**제어 관계:**
- **제어하는 기능:** CSS 변수 관리, 색상 값 계산
- **제어되는 기능:** 테마 변경 이벤트

**상세 설명:**
CSS 변수를 통한 동적 색상 체계 관리 시스템입니다.

**세부 기능:**
- CSS 커스텀 프로퍼티 관리
- 색상 팔레트 정의
- 의미적 색상 매핑 (primary, secondary, error 등)
- 색상 계산 함수 (lighten, darken, alpha)
- 색상 접근성 검사
- 색상 대비 계산
- 그라데이션 생성
- 색상 애니메이션 지원
- 색상 조화 생성
- 색상 변환 유틸리티
- 브랜드 색상 관리

### /themes/icon-theme.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-icons 라이브러리

**참조 관계 (References):**
- /config/themes/ - 아이콘 매핑 파일
- 파일 확장자 매핑 데이터

**제어 관리:**
- **제어하는 기능:** 파일 타입별 아이콘 매핑, 아이콘 테마 전환
- **제어되는 기능:** 파일 타입 변경, 테마 설정 변경

**상세 설명:**
파일 타입과 UI 요소에 적절한 아이콘을 매핑하고 관리합니다.

**세부 기능:**
- 파일 확장자별 아이콘 매핑
- 폴더 상태별 아이콘 (열림/닫힘)
- 언어별 아이콘 지원
- 커스텀 아이콘 팩 지원
- 아이콘 크기 조절
- 아이콘 색상 테마 적용
- 벡터/래스터 아이콘 혼용
- 아이콘 로딩 최적화
- 아이콘 폴백 처리
- 접근성 대체 텍스트
- 아이콘 캐싱

## /language-support

### /language-support/language-server-client.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- vscode-languageclient ^8.0.2
- vscode-languageserver-protocol ^3.17.2

**참조 관계 (References):**
- /api/language-server-protocol.tsx - LSP 통신
- /editor/intellisense/ - 인텔리센스 기능들
- /language-support/diagnostics.tsx - 진단 정보

**제어 관계:**
- **제어하는 기능:** 언어 서버 연결, LSP 요청/응답 처리
- **제어되는 기능:** 에디터 이벤트, 파일 변경 사항

**상세 설명:**
Language Server Protocol을 통해 다양한 언어의 고급 편집 기능을 제공합니다.

**세부 기능:**
- 다중 언어 서버 관리
- LSP 연결 관리 (시작/중지/재시작)
- 서버 능력(capabilities) 협상
- 문서 동기화 (텍스트 변경 사항)
- 자동완성 요청 처리
- 정의/참조 찾기
- 호버 정보 제공
- 시그니처 도움말
- 문서 포맷팅
- 코드 액션 제공
- 심볼 검색
- 작업공간 심볼
- 진단 정보 수신

### /language-support/syntax-highlighting.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- monaco-editor ^0.34.1
- textmate-grammar ^5.2.0

**참조 관계 (References):**
- /editor/editor-area.tsx - 에디터 구문 강조 적용
- /themes/color-scheme.tsx - 구문 강조 색상

**제어 관계:**
- **제어하는 기능:** 코드 토큰화, 구문 강조 적용
- **제어되는 기능:** 파일 언어 모드 변경

**상세 설명:**
TextMate 문법을 기반으로 100+ 언어의 구문 강조를 제공합니다.

**세부 기능:**
- TextMate 문법 지원
- 다중 언어 임베딩 (HTML 내 CSS/JS)
- 커스텀 문법 로드
- 구문 강조 테마 적용
- 증분 토큰화 (성능 최적화)
- 문법 규칙 캐싱
- 언어별 구성 옵션
- 폴딩 범위 제공
- 브래킷 매칭
- 들여쓰기 규칙
- 주석 토글 지원
- 코드 블록 인식

### /language-support/code-completion.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Monaco Editor Completion API

**참조 관계 (References):**
- /language-support/language-server-client.tsx - LSP 완성 요청
- /editor/intellisense/autocomplete-popup.tsx - 완성 UI

**제어 관계:**
- **제어하는 기능:** 자동완성 엔진, 완성 항목 생성
- **제어되는 기능:** 에디터 타이핑 이벤트, LSP 응답

**상세 설명:**
지능형 코드 자동완성 기능을 제공하는 핵심 엔진입니다.

**세부 기능:**
- 컨텍스트 인식 완성
- 타입 기반 완성
- 스니펫 확장
- 경로 자동완성
- 키워드 완성
- 사용자 정의 완성 제공자
- 완성 항목 순위 매기기
- 퍼지 매칭 필터링
- 완성 캐싱
- 증분 완성 업데이트
- 완성 문서 제공
- 자동 import 추가

### /language-support/code-navigation.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Language Server Protocol

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 네비게이션 요청
- /editor/editor-area.tsx - 커서 이동

**제어 관계:**
- **제어하는 기능:** 코드 네비게이션, 심볼 점프
- **제어되는 기능:** 사용자 네비게이션 요청

**상세 설명:**
코드 내에서의 지능형 네비게이션 기능을 제공합니다.

**세부 기능:**
- Go to Definition (F12)
- Go to Type Definition
- Go to Implementation
- Find All References
- Go to Declaration
- Peek Definition
- Call Hierarchy
- Type Hierarchy
- 네비게이션 히스토리
- 심볼 하이라이팅
- 참조 카운트 표시
- 크로스 파일 네비게이션

### /language-support/diagnostics.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Language Server Protocol

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 진단 수신
- /panel/problems/problems-panel.tsx - 문제점 패널
- /editor/intellisense/error-squiggles.tsx - 에러 표시

**제어 관계:**
- **제어하는 기능:** 진단 정보 관리, 문제점 집계
- **제어되는 기능:** 언어 서버 진단 이벤트

**상세 설명:**
코드의 오류, 경고, 정보를 수집하고 관리하는 시스템입니다.

**세부 기능:**
- 다중 소스 진단 집계
- 진단 심각도 분류
- 진단 위치 매핑
- 진단 메시지 관리
- 관련 정보 추적
- 진단 코드 제공
- 빠른 수정 제안
- 진단 필터링
- 진단 그룹화
- 실시간 진단 업데이트
- 진단 성능 최적화
- 진단 히스토리

## /extensions

### /extensions/extension-host.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Worker Threads API
- Node.js VM Module

**참조 관계 (References):**
- /extensions/extension-api.tsx - 확장 API 제공
- /extensions/extension-manager.tsx - 확장 관리

**제어 관계:**
- **제어하는 기능:** 확장 실행 환경 격리, 확장 프로세스 관리
- **제어되는 기능:** 확장 로드/언로드 요청

**상세 설명:**
확장이 실행되는 격리된 환경을 제공하여 보안과 안정성을 보장합니다.

**세부 기능:**
- 확장 샌드박스 환경
- 확장 프로세스 격리
- 메모리 관리 및 제한
- CPU 사용량 모니터링
- 확장 통신 채널
- 확장 오류 처리
- 확장 재시작 기능
- 확장 성능 프로파일링
- 리소스 사용량 추적
- 확장 디버깅 지원
- 핫 리로드 지원
- 확장 권한 관리

### /extensions/extension-api.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- VS Code Extension API 타입 정의

**참조 관계 (References):**
- /editor/editor-area.tsx - 에디터 API
- /workspace/workspace-manager.tsx - 워크스페이스 API
- /command-palette/command-palette.tsx - 명령 등록

**제어 관계:**
- **제어하는 기능:** 확장 API 구현, VS Code 호환성 제공
- **제어되는 기능:** 확장 API 호출

**상세 설명:**
VS Code Extension API와 호환되는 확장 개발 인터페이스를 제공합니다.

**세부 기능:**
- VS Code API 호환성
- 에디터 API (TextEditor, TextDocument)
- 워크스페이스 API
- 명령 등록 API
- 설정 API
- 웹뷰 API
- 터미널 API
- 파일 시스템 API
- 언어 기능 API
- 진단 API
- UI 구성 요소 API
- 이벤트 시스템

### /extensions/extension-manager.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- semver ^7.3.8
- node-tar ^6.1.13

**참조 관계 (References):**
- /extensions/extension-host.tsx - 확장 호스트
- /extensions/marketplace-client.tsx - 마켓플레이스
- /config/default-settings.json - 확장 설정

**제어 관계:**
- **제어하는 기능:** 확장 생명주기 관리, 의존성 해결
- **제어되는 기능:** 사용자 확장 요청, 마켓플레이스 응답

**상세 설명:**
확장의 전체 생명주기를 관리하는 핵심 시스템입니다.

**세부 기능:**
- 확장 설치/제거/업데이트
- 확장 활성화/비활성화
- 확장 의존성 관리
- 확장 버전 관리
- 확장 권한 검사
- 확장 백업/복원
- 확장 설정 관리
- 확장 오류 추적
- 확장 성능 모니터링
- 자동 업데이트
- 배치 작업 지원
- 확장 분석 수집

### /extensions/marketplace-client.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tanstack/react-query ^4.24.6
- axios ^1.3.4

**참조 관계 (References):**
- /extensions/extension-manager.tsx - 확장 설치
- /auth/auth-service.tsx - 인증 토큰

**제어 관계:**
- **제어하는 기능:** 마켓플레이스 API 통신, 확장 검색/다운로드
- **제어되는 기능:** 확장 검색 요청, 다운로드 요청

**상세 설명:**
VS Code Marketplace와 호환되는 확장 스토어 클라이언트입니다.

**세부 기능:**
- 확장 검색 API
- 확장 상세 정보 조회
- 확장 다운로드
- 확장 평점/리뷰 시스템
- 확장 카테고리 필터링
- 인기/추천 확장 조회
- 사용자 리뷰 작성
- 확장 신고 기능
- 개발자 정보 조회
- 확장 업데이트 확인
- 오프라인 모드 지원
- 캐싱 및 성능 최적화

## /workspace

### /workspace/workspace-manager.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- chokidar ^3.5.3 (파일 감시)
- glob ^8.1.0

**참조 관계 (References):**
- /workspace/file-watcher.tsx - 파일 시스템 감시
- /workspace/project-configuration.tsx - 프로젝트 설정
- /git/git-service.tsx - Git 저장소 정보

**제어 관계:**
- **제어하는 기능:** 워크스페이스 로드/저장, 멀티 폴더 관리
- **제어되는 기능:** 폴더 열기/닫기 요청, 파일 시스템 변경

**상세 설명:**
하나 이상의 폴더로 구성된 워크스페이스를 통합 관리하는 시스템입니다.

**세부 기능:**
- 멀티 루트 워크스페이스 지원
- 워크스페이스 파일 (.code-workspace) 관리
- 폴더별 설정 관리
- 워크스페이스 템플릿
- 프로젝트 자동 감지
- 워크스페이스 북마크
- 최근 워크스페이스 히스토리
- 워크스페이스 가져오기/내보내기
- 원격 워크스페이스 지원
- 워크스페이스 동기화
- 프로젝트 대시보드
- 워크스페이스 분석

### /workspace/file-watcher.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- chokidar ^3.5.3
- Worker Threads

**참조 관계 (References):**
- /sidebar/explorer/file-tree.tsx - 파일 트리 업데이트
- /search/search-engine.tsx - 검색 인덱스 업데이트

**제어 관계:**
- **제어하는 기능:** 파일 시스템 변경 감지, 이벤트 발생
- **제어되는 기능:** 파일 시스템 변경 사항

**상세 설명:**
파일 시스템의 변경사항을 실시간으로 감지하고 UI에 반영합니다.

**세부 기능:**
- 실시간 파일/폴더 변경 감지
- 재귀적 디렉토리 감시
- 파일 생성/수정/삭제/이동 이벤트
- 대량 변경사항 배치 처리
- 성능 최적화 (디바운싱)
- 무시 패턴 지원 (.gitignore 등)
- 네트워크 드라이브 지원
- 심볼릭 링크 처리
- 권한 변경 감지
- 파일 잠금 상태 추적
- 메모리 효율적 감시
- 크로스 플랫폼 호환성

### /workspace/project-configuration.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- JSON5 ^2.2.3

**참조 관계 (References):**
- /config/default-settings.json - 기본 설정
- /extensions/extension-manager.tsx - 프로젝트 확장

**제어 관계:**
- **제어하는 기능:** .vscode 폴더 설정 관리, 프로젝트별 구성
- **제어되는 기능:** 설정 파일 변경 사항

**상세 설명:**
프로젝트별 설정과 구성 파일을 관리하는 시스템입니다.

**세부 기능:**
- .vscode/settings.json 관리
- .vscode/launch.json 디버그 구성
- .vscode/tasks.json 작업 구성
- .vscode/extensions.json 추천 확장
- 워크스페이스별 설정 상속
- 설정 병합 규칙
- 설정 유효성 검사
- 설정 자동완성
- 설정 템플릿 제공
- 팀 설정 공유
- 설정 버전 관리
- 민감한 정보 보호

## /search

### /search/search-engine.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- lunr ^2.3.9 (검색 엔진)
- worker-timers ^7.0.40

**참조 관계 (References):**
- /workspace/file-watcher.tsx - 파일 변경 인덱싱
- /sidebar/search/search-panel.tsx - 검색 UI

**제어 관계:**
- **제어하는 기능:** 검색 인덱싱, 검색 실행, 결과 생성
- **제어되는 기능:** 검색 쿼리, 파일 내용 변경

**상세 설명:**
워크스페이스 전체에서 빠르고 정확한 텍스트 검색을 제공하는 엔진입니다.

**세부 기능:**
- 전문 검색 인덱싱
- 증분 인덱스 업데이트
- 정규식 검색 지원
- 퍼지 매칭
- 대소문자 구분/무시
- 전체 단어 일치
- 파일 타입 필터링
- 폴더별 검색 범위
- 검색 결과 하이라이팅
- 검색 성능 최적화
- 백그라운드 인덱싱
- 메모리 효율적 검색

### /search/file-search.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- fuse.js ^6.6.2

**참조 관계 (References):**
- /workspace/workspace-manager.tsx - 파일 목록
- /command-palette/quick-open.tsx - 빠른 열기

**제어 관계:**
- **제어하는 기능:** 파일명 검색, 빠른 파일 접근
- **제어되는 기능:** 파일명 검색 쿼리

**상세 설명:**
파일명을 기반으로 한 빠른 파일 검색 기능입니다.

**세부 기능:**
- 파일명 퍼지 검색
- 경로 포함 검색
- 최근 파일 우선 순위
- 파일 타입별 필터링
- 검색 결과 정렬
- 검색 히스토리
- 즐겨찾기 파일
- 파일 미리보기
- 키보드 네비게이션
- 검색 성능 최적화
- 대소문자 구분 옵션
- 정규식 패턴 지원

### /search/symbol-search.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Language Server Protocol

**참조 관계 (References):**
- /language-support/language-server-client.tsx - 심볼 정보
- /command-palette/quick-open.tsx - 심볼 네비게이션

**제어 관계:**
- **제어하는 기능:** 심볼 검색, 워크스페이스 심볼 인덱싱
- **제어되는 기능:** 심볼 검색 쿼리, 언어 서버 응답

**상세 설명:**
워크스페이스 전체의 코드 심볼을 검색하는 기능입니다.

**세부 기능:**
- 워크스페이스 심볼 검색
- 심볼 타입별 필터링 (클래스, 함수, 변수)
- 심볼 범위 검색 (파일 내, 프로젝트 전체)
- 심볼 정의 위치 표시
- 심볼 사용 빈도 추적
- 심볼 자동완성
- 심볼 계층 구조
- 심볼 검색 캐싱
- 다국어 심볼 지원
- 심볼 리팩토링 연동
- 검색 성능 최적화
- 심볼 의존성 추적

## /git

### /git/git-service.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- simple-git ^3.16.0
- @octokit/rest ^19.0.7

**참조 관계 (References):**
- /sidebar/source-control/scm-panel.tsx - Git UI
- /workspace/file-watcher.tsx - 파일 변경 감지

**제어 관계:**
- **제어하는 기능:** Git 명령 실행, 저장소 상태 관리
- **제어되는 기능:** 사용자 Git 작업 요청

**상세 설명:**
Git 버전 관리 시스템과의 모든 상호작용을 담당하는 서비스 레이어입니다.

**세부 기능:**
- Git 저장소 초기화/클론
- 브랜치 생성/전환/삭제/병합
- 커밋 생성/수정/되돌리기
- 스테이징 영역 관리
- 원격 저장소 관리 (push/pull/fetch)
- 태그 관리
- 스태시 관리
- Git 설정 관리
- 서브모듈 지원
- Git 훅 실행
- 저장소 상태 모니터링
- Git 성능 최적화

### /git/git-diff.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- diff ^5.1.0
- simple-git ^3.16.0

**참조 관계 (References):**
- /editor/diff-editor/diff-editor.tsx - 차이점 표시
- /git/git-service.tsx - Git 데이터

**제어 관계:**
- **제어하는 기능:** Git 차이점 계산, diff 뷰 생성
- **제어되는 기능:** 파일 변경 요청, diff 표시 요청

**상세 설명:**
Git의 변경사항을 계산하고 시각화하는 기능을 제공합니다.

**세부 기능:**
- 워킹 디렉토리 vs 인덱스 diff
- 인덱스 vs HEAD diff
- 커밋 간 diff
- 브랜치 간 diff
- 파일별 변경사항 계산
- 줄 단위/문자 단위 diff
- diff 통계 정보
- 바이너리 파일 감지
- 이동/이름 변경 감지
- 공백 변경 무시 옵션
- diff 성능 최적화
- 대용량 파일 처리

### /git/git-history.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- simple-git ^3.16.0
- date-fns ^2.29.3

**참조 관계 (References):**
- /sidebar/explorer/timeline-view.tsx - 타임라인 표시
- /git/git-service.tsx - Git 로그 데이터

**제어 관계:**
- **제어하는 기능:** Git 히스토리 조회, 커밋 정보 관리
- **제어되는 기능:** 히스토리 요청, 커밋 선택

**상세 설명:**
Git 커밋 히스토리와 브랜치 정보를 관리하고 표시합니다.

**세부 기능:**
- 커밋 히스토리 조회
- 브랜치 히스토리 추적
- 커밋 그래프 생성
- 커밋 검색 및 필터링
- 작성자별 커밋 분석
- 파일별 히스토리
- 태그 히스토리
- 머지 커밋 표시
- 커밋 메시지 파싱
- 히스토리 성능 최적화
- 페이지네이션 지원
- 상대적 시간 표시

### /git/git-merge.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- simple-git ^3.16.0
- diff3 ^0.0.3

**참조 관계 (References):**
- /sidebar/source-control/merge-conflicts.tsx - 충돌 UI
- /editor/diff-editor/diff-editor.tsx - 3-way 머지

**제어 관계:**
- **제어하는 기능:** Git 병합 작업, 충돌 해결
- **제어되는 기능:** 병합 요청, 충돌 해결 상태

**상세 설명:**
Git 브랜치 병합과 충돌 해결 기능을 제공합니다.

**세부 기능:**
- 브랜치 병합 (merge/rebase)
- 충돌 파일 감지
- 3-way 머지 지원
- 자동 충돌 해결
- 수동 충돌 해결 도구
- 병합 전략 선택
- 병합 미리보기
- 병합 취소/중단
- 병합 커밋 생성
- 빠른 병합 (fast-forward)
- 병합 통계 정보
- 병합 히스토리 추적

## /notification

### /notification/notification-service.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-hot-toast ^2.4.0

**참조 관계 (References):**
- /notification/toast.tsx - 토스트 알림
- /notification/progress-indicator.tsx - 진행률 표시

**제어 관계:**
- **제어하는 기능:** 알림 생성/관리, 알림 큐 처리
- **제어되는 기능:** 시스템 알림 요청, 사용자 알림 설정

**상세 설명:**
애플리케이션 전체의 알림 시스템을 통합 관리합니다.

**세부 기능:**
- 토스트 알림 관리
- 알림 우선순위 처리
- 알림 큐 시스템
- 알림 중복 방지
- 알림 그룹화
- 알림 지속 시간 관리
- 알림 액션 버튼
- 알림 히스토리
- 알림 설정 관리
- 무음 모드 지원
- 방해 금지 모드
- 알림 통계

### /notification/toast.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-spring ^9.6.1

**참조 관계 (References):**
- /themes/color-scheme.tsx - 알림 색상
- /notification/notification-service.tsx - 알림 데이터

**제어 관계:**
- **제어하는 기능:** 토스트 UI 표시, 애니메이션 처리
- **제어되는 기능:** 알림 생성/제거 이벤트

**상세 설명:**
일시적인 알림 메시지를 화면에 표시하는 UI 컴포넌트입니다.

**세부 기능:**
- 다양한 알림 타입 (성공, 에러, 경고, 정보)
- 슬라이드/페이드 애니메이션
- 자동 사라짐 타이머
- 수동 닫기 버튼
- 진행률 바 표시
- 액션 버튼 지원
- 스택 형태 배치
- 위치 설정 (상단/하단/중앙)
- 접근성 지원 (ARIA)
- 반응형 크기 조절
- 다크/라이트 테마 지원

### /notification/progress-indicator.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-circular-progressbar ^2.1.0

**참조 관계 (References):**
- /notification/notification-service.tsx - 진행률 데이터
- /themes/color-scheme.tsx - 진행률 색상

**제어 관계:**
- **제어하는 기능:** 진행률 시각화, 진행 상태 표시
- **제어되는 기능:** 비동기 작업 진행률

**상세 설명:**
장시간 실행되는 작업의 진행률을 시각적으로 표시합니다.

**세부 기능:**
- 선형 진행률 바
- 원형 진행률 표시
- 무한 로딩 애니메이션
- 단계별 진행률 (1/5, 2/5...)
- 진행률 라벨 표시
- 예상 완료 시간
- 작업 취소 버튼
- 백그라운드 진행률
- 다중 작업 진행률
- 진행률 알림 배지
- 진행률 색상 변경
- 접근성 지원

## /keyboard

### /keyboard/keybinding-service.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- mousetrap ^1.6.5
- react-hotkeys-hook ^4.3.8

**참조 관계 (References):**
- /config/keybindings.json - 기본 키바인딩
- /command-palette/command-palette.tsx - 명령 실행

**제어 관계:**
- **제어하는 기능:** 키보드 이벤트 처리, 명령 실행 트리거
- **제어되는 기능:** 사용자 키보드 입력

**상세 설명:**
애플리케이션 전체의 키보드 단축키를 통합 관리하는 시스템입니다.

**세부 기능:**
- 글로벌 키보드 단축키 관리
- 컨텍스트별 키바인딩
- 키 조합 인식 (Ctrl+K, Ctrl+S)
- 키바인딩 충돌 해결
- 사용자 정의 키바인딩
- 키바인딩 우선순위
- 키바인딩 비활성화
- 접근성 키보드 네비게이션
- 키바인딩 도움말
- 플랫폼별 키바인딩
- 키바인딩 녹화
- 키바인딩 통계

### /keyboard/chord-detection.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Event Timing API

**참조 관계 (References):**
- /keyboard/keybinding-service.tsx - 키바인딩 처리
- /notification/toast.tsx - 키 조합 표시

**제어 관계:**
- **제어하는 기능:** 연속 키 입력 감지, 시퀀스 처리
- **제어되는 기능:** 키보드 이벤트 시퀀스

**상세 설명:**
연속된 키 입력으로 구성된 복합 단축키를 감지하고 처리합니다.

**세부 기능:**
- 다단계 키 조합 감지 (Ctrl+K, Ctrl+S)
- 키 시퀀스 타이밍 관리
- 부분 매치 표시
- 키 조합 취소 처리
- 시퀀스 타임아웃
- 시각적 피드백
- 키 조합 미리보기
- 충돌 방지 로직
- 플랫폼별 처리
- 접근성 지원
- 성능 최적화
- 디버깅 도구

## /accessibility

### /accessibility/screen-reader.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- aria-live-announcer ^3.0.2

**참조 관계 (References):**
- 모든 UI 컴포넌트 (접근성 개선)
- /themes/color-scheme.tsx - 고대비 색상

**제어 관계:**
- **제어하는 기능:** 스크린 리더 지원, ARIA 라벨 관리
- **제어되는 기능:** UI 상태 변경, 사용자 네비게이션

**상세 설명:**
시각 장애인을 위한 스크린 리더 지원과 접근성 기능을 제공합니다.

**세부 기능:**
- ARIA 라벨 및 설명 제공
- 라이브 리전 알림
- 포커스 관리 및 순서
- 키보드 전용 네비게이션
- 의미적 HTML 구조
- 상태 변경 알림
- 랜드마크 역할 정의
- 테이블 헤더 연결
- 폼 라벨 연결
- 에러 메시지 연결
- 진행률 알림
- 동적 콘텐츠 알림

### /accessibility/high-contrast.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- CSS Media Queries

**참조 관계 (References):**
- /themes/color-scheme.tsx - 고대비 색상 정의
- /themes/theme-manager.tsx - 테마 전환

**제어 관계:**
- **제어하는 기능:** 고대비 모드 적용, 색상 대비 조정
- **제어되는 기능:** 시스템 고대비 설정, 사용자 설정

**상세 설명:**
시각 장애인과 저시력자를 위한 고대비 모드를 제공합니다.

**세부 기능:**
- 시스템 고대비 모드 감지
- 고대비 색상 팔레트
- 색상 대비 검사 (WCAG 2.1 AA/AAA)
- 텍스트 가독성 개선
- 포커스 인디케이터 강화
- 선택 상태 명확화
- 아이콘 대비 개선
- 배경/전경 색상 조정
- 그라데이션 제거
- 투명도 조정
- 색맹 친화적 색상
- 사용자 정의 대비 설정

### /accessibility/keyboard-navigation.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- focus-trap-react ^10.0.2

**참조 관계 (References):**
- /keyboard/keybinding-service.tsx - 키보드 입력
- 모든 상호작용 가능한 컴포넌트

**제어 관계:**
- **제어하는 기능:** 키보드 포커스 관리, 탭 순서 제어
- **제어되는 기능:** 키보드 네비게이션 이벤트

**상세 설명:**
마우스 없이 키보드만으로 모든 기능에 접근할 수 있게 하는 시스템입니다.

**세부 기능:**
- 논리적 탭 순서 관리
- 포커스 트랩 (모달, 드롭다운)
- Skip to main content 링크
- 포커스 표시기 (focus indicator)
- 키보드 단축키 힌트
- 방향키 네비게이션 (그리드, 트리)
- 엔터/스페이스 활성화
- 이스케이프 키 처리
- 페이지업/다운 스크롤
- 홈/엔드 키 처리
- 포커스 복원
- 가상 포커스 관리

## /performance

### /performance/virtual-scrolling.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-window ^1.8.8
- react-virtualized-auto-sizer ^1.0.20

**참조 관계 (References):**
- 대용량 리스트 컴포넌트들 (파일 트리, 검색 결과 등)
- /utils/debounce.tsx - 스크롤 이벤트 최적화

**제어 관계:**
- **제어하는 기능:** 가상 스크롤링 구현, 렌더링 최적화
- **제어되는 기능:** 스크롤 이벤트, 리스트 데이터 변경

**상세 설명:**
대용량 데이터 리스트의 성능을 최적화하는 가상 스크롤링 시스템입니다.

**세부 기능:**
- 고정 높이 가상 스크롤링
- 동적 높이 가상 스크롤링
- 수평 가상 스크롤링
- 그리드 가상화
- 스크롤 위치 복원
- 키보드 네비게이션 지원
- 접근성 지원 (스크린 리더)
- 무한 스크롤 지원
- 스크롤 성능 모니터링
- 메모리 사용량 최적화
- 버퍼 크기 조절
- 스크롤 바 동기화

### /performance/text-buffer.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Worker Threads API

**참조 관계 (References):**
- /editor/editor-area.tsx - 텍스트 편집기
- /utils/file-system.tsx - 파일 읽기/쓰기

**제어 관계:**
- **제어하는 기능:** 텍스트 데이터 관리, 메모리 최적화
- **제어되는 기능:** 텍스트 편집 작업, 파일 로드

**상세 설명:**
대용량 텍스트 파일을 효율적으로 처리하는 메모리 관리 시스템입니다.

**세부 기능:**
- 청크 기반 텍스트 관리
- 지연 로딩 (lazy loading)
- 압축 저장 (gzip)
- 증분 업데이트
- 실행 취소/다시 실행 최적화
- 메모리 풀링
- 가비지 컬렉션 최적화
- 백그라운드 처리
- 스트리밍 파일 읽기
- 이진 검색 최적화
- 텍스트 인덱싱
- 성능 프로파일링

### /performance/worker-threads.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- Web Workers API
- comlink ^4.4.1

**참조 관계 (References):**
- /search/search-engine.tsx - 백그라운드 검색
- /language-support/syntax-highlighting.tsx - 토큰화

**제어 관계:**
- **제어하는 기능:** 워커 스레드 생성/관리, 작업 분배
- **제어되는 기능:** 무거운 계산 작업, 파일 처리 작업

**상세 설명:**
무거운 작업을 백그라운드에서 처리하여 UI 반응성을 유지하는 시스템입니다.

**세부 기능:**
- 웹 워커 풀 관리
- 작업 큐 시스템
- 메시지 패싱 최적화
- 결과 캐싱
- 워커 라이프사이클 관리
- 에러 처리 및 복구
- 진행률 보고
- 작업 취소 지원
- 동적 워커 생성
- 워커 로드 밸런싱
- 메모리 사용량 모니터링
- 성능 메트릭 수집

## /localization

### /localization/i18n.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- react-i18next ^12.1.5
- i18next ^22.4.10

**참조 관계 (References):**
- /localization/locale-provider.tsx - 로케일 제공
- 모든 UI 컴포넌트 (번역 텍스트)

**제어 관계:**
- **제어하는 기능:** 다국어 번역 시스템, 로케일 관리
- **제어되는 기능:** 언어 설정 변경

**상세 설명:**
애플리케이션의 다국어 지원을 위한 국제화 시스템입니다.

**세부 기능:**
- 다국어 번역 파일 관리
- 동적 언어 전환
- 네임스페이스 기반 번역
- 복수형 처리
- 변수 삽입 (interpolation)
- 중첩된 번역 키
- 폴백 언어 지원
- 번역 누락 감지
- 컨텍스트 기반 번역
- 날짜/시간 형식화
- 숫자 형식화
- RTL (우횡서) 지원

### /localization/locale-provider.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- date-fns/locale

**참조 관계 (References):**
- /localization/i18n.tsx - 번역 시스템
- /config/default-settings.json - 언어 설정

**제어 관계:**
- **제어하는 기능:** 로케일 상태 관리, 언어별 설정 적용
- **제어되는 기능:** 사용자 언어 선택, 시스템 로케일

**상세 설명:**
현재 로케일에 따른 언어와 지역 설정을 관리합니다.

**세부 기능:**
- 브라우저 언어 자동 감지
- 사용자 언어 선택 저장
- 지역별 형식 설정
- 통화 형식화
- 시간대 처리
- 로케일별 정렬
- 언어 방향 (LTR/RTL)
- 폰트 설정
- 입력 방법 설정
- 키보드 레이아웃
- 로케일 폴백 체인
- 동적 로케일 로딩

## /utils

### /utils/file-system.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- @tauri-apps/api ^1.2.0
- path-browserify ^1.0.1

**참조 관계 (References):**
- 파일 관련 모든 컴포넌트
- /workspace/workspace-manager.tsx

**제어 관계:**
- **제어하는 기능:** 파일 시스템 추상화, 크로스 플랫폼 파일 작업
- **제어되는 기능:** 파일 읽기/쓰기 요청

**상세 설명:**
플랫폼별 파일 시스템 차이를 추상화하는 유틸리티 레이어입니다.

**세부 기능:**
- 파일 읽기/쓰기/삭제
- 디렉토리 생성/삭제
- 파일 복사/이동
- 파일 권한 관리
- 파일 속성 조회
- 경로 정규화
- 상대/절대 경로 변환
- 파일 존재 확인
- 심볼릭 링크 처리
- 임시 파일 생성
- 파일 잠금 처리
- 에러 처리 및 재시도

### /utils/path-utils.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- path-browserify ^1.0.1

**참조 관계 (References):**
- /utils/file-system.tsx - 파일 시스템 작업
- 경로 처리가 필요한 모든 컴포넌트

**제어 관계:**
- **제어하는 기능:** 경로 문자열 처리, 경로 계산
- **제어되는 기능:** 파일 경로 입력

**상세 설명:**
파일 경로 처리와 조작을 위한 크로스 플랫폼 유틸리티입니다.

**세부 기능:**
- 경로 정규화 (normalize)
- 경로 결합 (join)
- 상대 경로 계산 (relative)
- 절대 경로 변환 (resolve)
- 파일명 추출 (basename)
- 디렉토리명 추출 (dirname)
- 확장자 추출 (extname)
- 플랫폼별 경로 분리자 처리
- 경로 유효성 검사
- 경로 이스케이프 처리
- 글롭 패턴 매칭
- 경로 비교 함수

### /utils/event-emitter.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- eventemitter3 ^4.0.7

**참조 관계 (References):**
- 이벤트 통신이 필요한 모든 컴포넌트
- /state/global-state.tsx

**제어 관계:**
- **제어하는 기능:** 이벤트 발행/구독, 컴포넌트 간 통신
- **제어되는 기능:** 이벤트 리스너 등록/해제

**상세 설명:**
컴포넌트 간 느슨한 결합의 통신을 위한 이벤트 시스템입니다.

**세부 기능:**
- 타입 안전한 이벤트 정의
- 이벤트 발행 (emit)
- 이벤트 구독 (on/off)
- 일회성 이벤트 (once)
- 이벤트 체이닝
- 네임스페이스 지원
- 와일드카드 이벤트
- 이벤트 버블링
- 이벤트 취소
- 성능 모니터링
- 메모리 누수 방지
- 디버깅 도구

### /utils/debounce.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- lodash.debounce ^4.0.8

**참조 관계 (References):**
- 성능 최적화가 필요한 모든 컴포넌트
- /search/search-engine.tsx

**제어 관계:**
- **제어하는 기능:** 함수 실행 제어, 성능 최적화
- **제어되는 기능:** 빈번한 이벤트 호출

**상세 설명:**
빈번한 함수 호출을 제어하여 성능을 최적화하는 유틸리티입니다.

**세부 기능:**
- 디바운스 (debounce) 구현
- 스로틀 (throttle) 구현
- 지연 시간 설정
- 즉시 실행 옵션
- 취소 기능
- 플러시 기능
- 타입 안전성
- React Hook 통합
- 메모리 효율성
- 컴포넌트 언마운트 처리
- 성능 메트릭 수집
- 디버깅 지원

## /state

### /state/global-state.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- zustand ^4.3.6
- immer ^9.0.19

**참조 관계 (References):**
- 상태 관리가 필요한 모든 컴포넌트
- /state/editor-state.tsx, /state/workspace-state.tsx

**제어 관계:**
- **제어하는 기능:** 전역 상태 관리, 상태 영속화
- **제어되는 기능:** 컴포넌트 상태 변경 요청

**상세 설명:**
애플리케이션의 전역 상태를 통합 관리하는 상태 관리 시스템입니다.

**세부 기능:**
- 중앙 집중식 상태 관리
- 불변성 보장 (Immer)
- 상태 구독/업데이트
- 상태 영속화 (LocalStorage)
- 상태 미들웨어 지원
- DevTools 연동
- 타입 안전성
- 상태 분할 (slice)
- 비동기 액션 지원
- 상태 히스토리
- 상태 디버깅
- 성능 최적화

### /state/editor-state.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- zustand ^4.3.6

**참조 관계 (References):**
- /editor/ 관련 모든 컴포넌트
- /state/global-state.tsx

**제어 관계:**
- **제어하는 기능:** 에디터 상태 관리, 탭/그룹 상태
- **제어되는 기능:** 에디터 UI 상태 변경

**상세 설명:**
에디터와 관련된 모든 상태를 관리하는 전용 상태 스토어입니다.

**세부 기능:**
- 열린 탭 목록 관리
- 활성 에디터 추적
- 에디터 그룹 레이아웃
- 커서 위치 저장
- 스크롤 위치 저장
- 선택 영역 상태
- 에디터 설정 상태
- 찾기/바꾸기 상태
- 미니맵 표시 상태
- 브래드크럼 상태
- 탭 고정 상태
- 에디터 분할 상태

### /state/workspace-state.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- zustand ^4.3.6

**참조 관계 (References):**
- /workspace/ 관련 컴포넌트들
- /sidebar/explorer/ 컴포넌트들

**제어 관계:**
- **제어하는 기능:** 워크스페이스 상태 관리, 파일 트리 상태
- **제어되는 기능:** 워크스페이스 변경 이벤트

**상세 설명:**
워크스페이스와 파일 시스템 관련 상태를 관리합니다.

**세부 기능:**
- 워크스페이스 폴더 목록
- 파일 트리 펼침/축소 상태
- 선택된 파일/폴더
- 최근 워크스페이스 히스토리
- 워크스페이스 설정
- 파일 감시 상태
- Git 저장소 상태
- 프로젝트 구성 상태
- 검색 인덱스 상태
- 파일 필터 설정
- 숨김 파일 표시 설정
- 탐색기 레이아웃 상태

## /config

### /config/default-settings.json
**구조:**
```json
{
  "editor": {
    "fontSize": 14,
    "fontFamily": "Consolas, 'Courier New', monospace",
    "tabSize": 4,
    "insertSpaces": true,
    "wordWrap": "off",
    "lineNumbers": "on",
    "minimap": { "enabled": true },
    "cursorBlinking": "blink",
    "autoSave": "afterDelay"
  },
  "workbench": {
    "colorTheme": "Default Dark+",
    "iconTheme": "vs-seti",
    "sideBar": { "location": "left" },
    "panel": { "defaultLocation": "bottom" },
    "activityBar": { "visible": true },
    "statusBar": { "visible": true }
  },
  "files": {
    "autoSave": "afterDelay",
    "autoSaveDelay": 1000,
    "encoding": "utf8",
    "eol": "\n",
    "insertFinalNewline": false,
    "trimTrailingWhitespace": false
  },
  "search": {
    "exclude": {
      "**/node_modules": true,
      "**/bower_components": true,
      "**/*.code-search": true
    },
    "useRipgrep": true,
    "smartCase": true
  },
  "git": {
    "enabled": true,
    "path": null,
    "autorefresh": true,
    "autofetch": false,
    "confirmSync": true
  },
  "terminal": {
    "integrated": {
      "shell": {
        "windows": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
        "osx": "/bin/zsh",
        "linux": "/bin/bash"
      },
      "fontSize": 14,
      "fontFamily": "Consolas, 'Courier New', monospace"
    }
  },
  "debug": {
    "openDebug": "openOnDebugBreak",
    "inlineValues": true,
    "toolBarLocation": "floating"
  },
  "extensions": {
    "autoUpdate": true,
    "autoCheckUpdates": true,
    "ignoreRecommendations": false
  }
}
```

### /config/keybindings.json
**구조:**
```json
[
  { "key": "ctrl+n", "command": "workbench.action.files.newUntitledFile" },
  { "key": "ctrl+o", "command": "workbench.action.files.openFile" },
  { "key": "ctrl+s", "command": "workbench.action.files.save" },
  { "key": "ctrl+shift+s", "command": "workbench.action.files.saveAs" },
  { "key": "ctrl+w", "command": "workbench.action.closeActiveEditor" },
  { "key": "ctrl+shift+t", "command": "workbench.action.reopenClosedEditor" },
  { "key": "ctrl+tab", "command": "workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup" },
  { "key": "ctrl+shift+p", "command": "workbench.action.showCommands" },
  { "key": "ctrl+p", "command": "workbench.action.quickOpen" },
  { "key": "ctrl+shift+e", "command": "workbench.view.explorer" },
  { "key": "ctrl+shift+f", "command": "workbench.view.search" },
  { "key": "ctrl+shift+g", "command": "workbench.view.scm" },
  { "key": "ctrl+shift+d", "command": "workbench.view.debug" },
  { "key": "ctrl+shift+x", "command": "workbench.view.extensions" },
  { "key": "ctrl+`", "command": "workbench.action.terminal.toggleTerminal" },
  { "key": "ctrl+j", "command": "workbench.action.togglePanel" },
  { "key": "ctrl+b", "command": "workbench.action.toggleSidebarVisibility" },
  { "key": "f5", "command": "workbench.action.debug.start" },
  { "key": "ctrl+f5", "command": "workbench.action.debug.run" },
  { "key": "shift+f5", "command": "workbench.action.debug.stop" },
  { "key": "f9", "command": "editor.debug.action.toggleBreakpoint" },
  { "key": "f10", "command": "workbench.action.debug.stepOver" },
  { "key": "f11", "command": "workbench.action.debug.stepInto" },
  { "key": "shift+f11", "command": "workbench.action.debug.stepOut" }
]
```

### /config/themes/

#### /config/themes/dark-theme.json
VS Code Dark+ 테마 호환 색상 정의

#### /config/themes/light-theme.json  
VS Code Light+ 테마 호환 색상 정의

#### /config/themes/high-contrast-theme.json
고대비 접근성 테마 색상 정의

## /api

### /api/extension-api.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- VS Code Extension API 타입 정의

**참조 관계 (References):**
- /extensions/extension-host.tsx - API 구현체
- 모든 VS Code API를 사용하는 확장들

**제어 관계:**
- **제어하는 기능:** VS Code Extension API 구현, 확장 인터페이스 제공
- **제어되는 기능:** 확장의 API 호출

**상세 설명:**
VS Code Extension API와 100% 호환되는 확장 개발 인터페이스입니다.

**세부 기능:**
- vscode.window API (에디터, 터미널, 웹뷰)
- vscode.workspace API (파일 시스템, 설정)
- vscode.commands API (명령 등록/실행)
- vscode.languages API (언어 기능 등록)
- vscode.debug API (디버깅 기능)
- vscode.extensions API (확장 관리)
- vscode.env API (환경 정보)
- vscode.Uri API (URI 처리)
- 이벤트 시스템 (EventEmitter)
- 디스포저블 패턴
- 설정 관리 API
- 상태 저장 API

### /api/language-server-protocol.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- vscode-languageserver-protocol ^3.17.2
- vscode-jsonrpc ^8.0.2

**참조 관계 (References):**
- /language-support/language-server-client.tsx - LSP 클라이언트
- 언어 서버 프로세스들

**제어 관계:**
- **제어하는 기능:** LSP 메시지 처리, 언어 서버 통신
- **제어되는 기능:** 언어 서버 프로세스

**상세 설명:**
Language Server Protocol의 완전한 구현체입니다.

**세부 기능:**
- LSP 초기화 및 능력 협상
- 텍스트 문서 동기화
- 완성 요청/응답 (textDocument/completion)
- 호버 정보 (textDocument/hover)
- 시그니처 도움말 (textDocument/signatureHelp)
- 정의 찾기 (textDocument/definition)
- 참조 찾기 (textDocument/references)
- 문서 포맷팅 (textDocument/formatting)
- 코드 액션 (textDocument/codeAction)
- 진단 발행 (textDocument/publishDiagnostics)
- 워크스페이스 심볼 (workspace/symbol)
- 구성 변경 (workspace/didChangeConfiguration)

### /api/debug-adapter-protocol.tsx
**의존성 (Dependencies):**
- React 18+, TypeScript 4.8+
- vscode-debugprotocol ^1.51.0
- ws ^8.13.0

**참조 관계 (References):**
- /sidebar/debug/debug-panel.tsx - 디버그 UI
- 디버그 어댑터 프로세스들

**제어 관계:**
- **제어하는 기능:** DAP 메시지 처리, 디버거 통신
- **제어되는 기능:** 디버그 어댑터 프로세스

**상세 설명:**
Debug Adapter Protocol의 완전한 구현체입니다.

**세부 기능:**
- DAP 초기화 및 능력 확인
- 디버그 세션 시작/중지 (launch/attach)
- 중단점 설정/제거 (setBreakpoints)
- 실행 제어 (continue, next, stepIn, stepOut)
- 스택 추적 (stackTrace)
- 변수 조회 (variables, scopes)
- 표현식 평가 (evaluate)
- 소스 조회 (source)
- 스레드 관리 (threads)
- 예외 정보 (exceptionInfo)
- 모듈 정보 (modules)
- 로그 포인트 지원
- 조건부 중단점

---

# 시스템 통합 및 상호작용 다이어그램

## 핵심 데이터 플로우

### 1. 파일 열기 플로우
```
사용자 요청 → /menu/file-menu.tsx → /dialogs/file-dialogs/open-file-dialog.tsx 
→ /utils/file-system.tsx → /workspace/workspace-manager.tsx 
→ /editor/editor-group.tsx → /editor/editor-area.tsx
→ /language-support/language-server-client.tsx → /themes/syntax-highlighting.tsx
```

### 2. 검색 실행 플로우
```
사용자 입력 → /sidebar/search/search-input.tsx → /search/search-engine.tsx
→ /performance/worker-threads.tsx → /sidebar/search/search-results.tsx
→ /editor/editor-area.tsx (결과 표시)
```

### 3. 디버깅 플로우
```
디버그 시작 → /menu/run-menu.tsx → /sidebar/debug/debug-panel.tsx
→ /api/debug-adapter-protocol.tsx → /sidebar/debug/debug-toolbar.tsx
→ /panel/debug-console/debug-console.tsx → /editor/editor-area.tsx (중단점)
```

### 4. Git 작업 플로우
```
파일 수정 → /workspace/file-watcher.tsx → /git/git-service.tsx
→ /sidebar/source-control/scm-panel.tsx → /sidebar/source-control/changes-list.tsx
→ /git/git-diff.tsx → /editor/diff-editor/diff-editor.tsx
```

### 5. 확장 설치 플로우
```
확장 검색 → /sidebar/extensions/extension-search.tsx → /extensions/marketplace-client.tsx
→ /extensions/extension-manager.tsx → /extensions/extension-host.tsx
→ /extensions/extension-api.tsx
```

## 성능 최적화 전략

### 1. 렌더링 최적화
- **가상화 스크롤**: 대용량 리스트 처리 (/performance/virtual-scrolling.tsx)
- **지연 로딩**: 필요한 시점에 컴포넌트 로드
- **메모이제이션**: React.memo, useMemo, useCallback 활용
- **청크 분할**: 코드 스플리팅으로 초기 로딩 시간 단축

### 2. 메모리 관리
- **텍스트 버퍼**: 대용량 파일 효율적 처리 (/performance/text-buffer.tsx)
- **가비지 컬렉션**: 명시적 메모리 해제
- **캐싱 전략**: LRU 캐시로 자주 사용되는 데이터 관리
- **메모리 풀링**: 객체 재사용으로 할당/해제 오버헤드 감소

### 3. 네트워크 최적화
- **요청 배칭**: 여러 API 요청을 묶어서 처리
- **응답 캐싱**: 반복적인 요청 결과 캐시
- **압축**: gzip/brotli 압축으로 전송 데이터 크기 최소화
- **CDN 활용**: 정적 리소스 빠른 로딩

### 4. 백그라운드 처리
- **워커 스레드**: CPU 집약적 작업 분리 (/performance/worker-threads.tsx)
- **비동기 처리**: Promise/async-await 패턴
- **큐 시스템**: 작업 순서 관리 및 우선순위 처리
- **배치 처리**: 여러 작업을 묶어서 효율적으로 처리

## 보안 고려사항

### 1. 확장 보안
- **샌드박스 환경**: 확장 실행 격리 (/extensions/extension-host.tsx)
- **권한 시스템**: 확장별 접근 권한 제한
- **코드 서명**: 확장 무결성 검증
- **동적 분석**: 악성 코드 탐지

### 2. 파일 시스템 보안
- **경로 검증**: 디렉토리 트래버설 공격 방지
- **권한 확인**: 파일 접근 권한 검사
- **입력 검증**: 파일명 및 내용 유효성 검사
- **암호화**: 민감한 설정 파일 암호화

### 3. 네트워크 보안
- **HTTPS 강제**: 모든 외부 통신 암호화
- **토큰 관리**: 인증 토큰 안전한 저장
- **CSRF 방지**: 교차 사이트 요청 위조 방지
- **XSS 방지**: 사용자 입력 이스케이프 처리

### 4. 데이터 보호
- **로컬 스토리지 암호화**: 민감한 정보 보호
- **메모리 클리어**: 사용 후 메모리 초기화
- **로그 필터링**: 민감한 정보 로그 제외
- **백업 암호화**: 설정 백업 파일 보호

## 접근성 준수사항

### 1. 키보드 네비게이션
- **탭 순서**: 논리적 포커스 순서 (/accessibility/keyboard-navigation.tsx)
- **단축키**: 모든 기능에 키보드 접근
- **포커스 표시**: 현재 포커스 명확한 시각화
- **트랩 관리**: 모달에서 포커스 제한

### 2. 스크린 리더 지원
- **ARIA 라벨**: 모든 UI 요소 적절한 라벨 (/accessibility/screen-reader.tsx)
- **의미적 구조**: HTML5 시맨틱 태그 사용
- **상태 알림**: 동적 변경사항 알림
- **라이브 리전**: 실시간 업데이트 영역

### 3. 시각적 접근성
- **색상 대비**: WCAG 2.1 AA/AAA 준수 (/accessibility/high-contrast.tsx)
- **고대비 모드**: 시각 장애인용 테마
- **확대/축소**: 텍스트 크기 조절 지원
- **색맹 지원**: 색상만으로 정보 전달 금지

### 4. 인지적 접근성
- **일관된 UI**: 예측 가능한 인터페이스
- **에러 메시지**: 명확하고 도움이 되는 오류 안내
- **도움말**: 컨텍스트 센시티브 도움말
- **실행 취소**: 모든 중요한 작업에 실행 취소 제공

## 테스트 전략

### 1. 단위 테스트
- **컴포넌트 테스트**: React Testing Library 사용
- **유틸리티 테스트**: 순수 함수 테스트
- **훅 테스트**: 커스텀 훅 동작 검증
- **모킹**: 외부 의존성 모킹

### 2. 통합 테스트
- **API 테스트**: 언어 서버/디버그 어댑터 통신
- **파일 시스템 테스트**: 실제 파일 작업 검증
- **확장 테스트**: 확장 로딩 및 실행 테스트
- **Git 통합 테스트**: Git 명령 실행 검증

### 3. E2E 테스트
- **사용자 시나리오**: Playwright/Cypress 사용
- **크로스 브라우저**: 다양한 브라우저 호환성
- **성능 테스트**: 로딩 시간 및 반응성 측정
- **접근성 테스트**: axe-core 자동 검사

### 4. 시각적 회귀 테스트
- **스냅샷 테스트**: UI 컴포넌트 시각적 변화 감지
- **크로스 플랫폼**: 다양한 OS에서 동일한 렌더링
- **테마 테스트**: 모든 테마에서 정상 표시
- **반응형 테스트**: 다양한 화면 크기 대응

## 배포 및 업데이트 전략

### 1. 빌드 파이프라인
- **자동화된 빌드**: CI/CD 파이프라인 구축
- **품질 게이트**: 테스트 통과 후 배포
- **보안 스캔**: 정적/동적 보안 분석
- **의존성 검사**: 취약점 있는 패키지 탐지

### 2. 배포 전략
- **점진적 배포**: 카나리/블루-그린 배포
- **롤백 계획**: 문제 발생 시 즉시 이전 버전 복구
- **A/B 테스트**: 새 기능의 사용자 반응 측정
- **피처 플래그**: 기능별 점진적 활성화

### 3. 자동 업데이트
- **백그라운드 다운로드**: 사용 중 업데이트 준비
- **델타 업데이트**: 변경된 부분만 다운로드
- **무결성 검증**: 업데이트 파일 검증
- **롤백 지원**: 업데이트 실패 시 자동 복구

### 4. 원격 측정
- **사용량 분석**: 기능별 사용 빈도 측정
- **성능 모니터링**: 실시간 성능 지표 수집
- **오류 추적**: 크래시 및 오류 자동 보고
- **사용자 피드백**: 통합된 피드백 수집 시스템

## 확장 생태계 지원

### 1. 확장 개발 도구
- **Yeoman 생성기**: 확장 프로젝트 템플릿
- **개발 모드**: 확장 디버깅 및 핫 리로드
- **API 문서**: 자동 생성된 API 레퍼런스
- **샘플 확장**: 다양한 유형의 예제 제공

### 2. 마켓플레이스
- **확장 검색**: 카테고리 및 태그 기반 검색
- **평점 시스템**: 사용자 평가 및 리뷰
- **자동 업데이트**: 확장 자동 업데이트 지원
- **개발자 대시보드**: 확장 통계 및 관리

### 3. 확장 타입 지원
- **언어 확장**: 새로운 프로그래밍 언어 지원
- **테마 확장**: 색상 테마 및 아이콘 팩
- **디버거 확장**: 언어별 디버깅 지원
- **도구 확장**: 개발 도구 통합

### 4. 호환성 보장
- **API 버전 관리**: 하위 호환성 유지
- **마이그레이션 가이드**: 버전 업그레이드 지원
- **테스트 프레임워크**: 확장 호환성 테스트
- **커뮤니티 지원**: 개발자 포럼 및 지원

## 다국어화 지원

### 1. 번역 관리
- **번역 키 추출**: 자동화된 번역 키 수집
- **번역 메모리**: 기존 번역 재사용
- **복수형 처리**: 언어별 복수형 규칙
- **컨텍스트 제공**: 번역자를 위한 상황 설명

### 2. 지역화 기능
- **날짜/시간 형식**: 지역별 표준 형식
- **숫자 형식**: 천 단위 구분자 및 소수점
- **통화 표시**: 지역별 통화 단위
- **주소 형식**: 국가별 주소 체계

### 3. RTL 지원
- **텍스트 방향**: 우횡서 언어 지원
- **레이아웃 미러링**: UI 요소 좌우 반전
- **텍스트 정렬**: 언어별 적절한 정렬
- **입력 방향**: 텍스트 입력 방향 자동 감지

### 4. 폰트 지원
- **다국어 폰트**: 모든 문자 집합 지원
- **폰트 폴백**: 지원하지 않는 문자 대체
- **폰트 크기 조절**: 언어별 최적 크기
- **선호도 설정**: 사용자 폰트 선택

## 개발 도구 및 디버깅

### 1. 개발자 도구
- **컴포넌트 인스펙터**: React 컴포넌트 트리 검사
- **상태 디버거**: 전역 상태 실시간 모니터링
- **성능 프로파일러**: 렌더링 성능 분석
- **메모리 분석**: 메모리 사용량 및 누수 탐지

### 2. 로깅 시스템
- **구조화된 로그**: JSON 형태 로그 출력
- **로그 레벨**: Error, Warn, Info, Debug 레벨
- **컨텍스트 정보**: 사용자 액션 및 시스템 상태
- **로그 필터링**: 카테고리별 로그 필터

### 3. 오류 처리
- **에러 바운더리**: React 컴포넌트 에러 포착
- **전역 오류 핸들러**: 처리되지 않은 예외 처리
- **오류 리포팅**: 자동 오류 보고 시스템
- **복구 메커니즘**: 오류 발생 시 자동 복구

### 4. 개발 환경
- **핫 모듈 교체**: 개발 중 실시간 코드 업데이트
- **소스맵**: 프로덕션 환경에서 원본 코드 디버깅
- **환경 분리**: 개발/스테이징/프로덕션 환경 구분
- **설정 관리**: 환경별 설정 파일 관리

## 시스템 요구사항

### 1. 최소 시스템 요구사항
- **메모리**: 4GB RAM (8GB 권장)
- **디스크**: 2GB 여유 공간
- **프로세서**: Intel i3 또는 AMD 동급 이상
- **운영체제**: Windows 10, macOS 10.14, Ubuntu 18.04 이상

### 2. 브라우저 지원
- **Chrome**: 88 이상
- **Firefox**: 85 이상  
- **Safari**: 14 이상
- **Edge**: 88 이상

### 3. 네트워크 요구사항
- **최소 대역폭**: 1Mbps (확장 다운로드용)
- **권장 대역폭**: 10Mbps (원격 개발용)
- **프록시 지원**: 기업 방화벽 환경 지원
- **오프라인 모드**: 기본 편집 기능 오프라인 사용

### 4. 확장성 목표
- **파일 크기**: 최대 100MB 파일 지원
- **프로젝트 크기**: 100,000개 파일 프로젝트 지원
- **동시 사용자**: 10,000명 동시 접속 지원
- **응답 시간**: 모든 작업 100ms 이내 응답

## 마이그레이션 및 호환성

### 1. VS Code 호환성
- **설정 파일**: settings.json 100% 호환
- **키바인딩**: keybindings.json 호환
- **확장 API**: Extension API 완전 호환
- **워크스페이스**: .code-workspace 파일 호환

### 2. 데이터 마이그레이션
- **설정 가져오기**: VS Code 설정 자동 가져오기
- **확장 마이그레이션**: 설치된 확장 목록 이전
- **테마 호환성**: VS Code 테마 그대로 사용
- **스니펫 이전**: 사용자 정의 스니펫 이전

### 3. 프로젝트 호환성
- **빌드 도구**: 기존 빌드 설정 그대로 사용
- **디버그 구성**: launch.json 파일 호환
- **작업 정의**: tasks.json 파일 호환
- **Git 통합**: 기존 Git 저장소 그대로 사용

### 4. 확장 에코시스템
- **마켓플레이스**: VS Code Marketplace 활용
- **확장 포맷**: VSIX 패키지 형식 지원
- **API 호환성**: 확장 수정 없이 동작
- **업데이트 경로**: 기존 확장 자동 업데이트

이 완전한 아키텍처 명세서는 VS Code와 동일한 기능을 제공하는 소프트웨어 개발을 위한 포괄적인 설계 문서입니다. 각 컴포넌트는 독립적으로 개발 가능하면서도 전체 시스템과 완벽하게 통합되도록 설계되었습니다.