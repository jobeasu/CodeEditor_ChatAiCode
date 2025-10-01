# 윈도우에서 PySide6 VSCode UI 실행 가이드

## 📋 사전 준비사항

### 1. Python 설치 확인
```cmd
python --version
```
- Python 3.8 이상이 필요합니다
- 없다면 [python.org](https://www.python.org/downloads/)에서 다운로드

### 2. pip 업그레이드
```cmd
python -m pip install --upgrade pip
```

## 🔧 단계별 설정 절차

### 단계 1: 프로젝트 폴더 생성
```cmd
# 원하는 위치에 폴더 생성 (예: 바탕화면)
cd Desktop
mkdir vscode_ui_project
cd vscode_ui_project
```

### 단계 2: 가상환경 생성
```cmd
# 가상환경 생성
python -m venv vscode_env

# 가상환경 활성화 (윈도우)
vscode_env\Scripts\activate
```

**✅ 성공 확인**: 명령 프롬프트 앞에 `(vscode_env)`가 표시되면 성공

### 단계 3: PySide6 설치
```cmd
# 가상환경이 활성화된 상태에서 실행
pip install PySide6
```

### 단계 4: 코드 파일 생성
프로젝트 폴더에 `main.py` 파일을 생성하고 앞서 제공한 코드를 복사

### 단계 5: 실행
```cmd
# 가상환경이 활성화된 상태에서
python main.py
```

## 🚨 일반적인 오류 해결

### 오류 1: `python` 명령어를 찾을 수 없음
```cmd
# 해결방법: py 명령어 사용
py -m venv vscode_env
py -m pip install PySide6
py main.py
```

### 오류 2: 권한 오류
```cmd
# 관리자 권한으로 CMD 실행 후 다시 시도
# 또는 사용자 설치로 변경
pip install --user PySide6
```

### 오류 3: 가상환경 활성화 안됨
```cmd
# PowerShell 사용 시
vscode_env\Scripts\Activate.ps1

# 만약 실행 정책 오류 발생 시
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 오류 4: 모듈을 찾을 수 없음
```cmd
# 현재 위치 확인
where python
pip list

# PySide6 재설치
pip uninstall PySide6
pip install PySide6
```

## 📁 완성된 폴더 구조
```
vscode_ui_project/
├── vscode_env/          # 가상환경 폴더
│   ├── Scripts/
│   ├── Lib/
│   └── ...
├── main.py              # 메인 실행 파일
└── README.md           # 선택사항
```

## 🔄 매번 실행할 때

### 1단계: 가상환경 활성화
```cmd
cd vscode_ui_project
vscode_env\Scripts\activate
```

### 2단계: 프로그램 실행
```cmd
python main.py
```

### 3단계: 종료 후 가상환경 비활성화
```cmd
deactivate
```

## 🛠️ 배치 파일로 간편 실행

`run.bat` 파일을 만들어서 더 쉽게 실행할 수 있습니다:

```batch
@echo off
echo VSCode UI 프로그램을 시작합니다...
cd /d "%~dp0"
call vscode_env\Scripts\activate
python main.py
pause
```

이후 `run.bat` 파일을 더블클릭하면 바로 실행됩니다.

## 🐛 추가 디버깅 팁

### 상세한 오류 정보 확인
```cmd
python -v main.py  # 상세 출력
python -u main.py  # 버퍼링 없는 출력
```

### 설치된 패키지 확인
```cmd
pip list
pip show PySide6
```

### Python 경로 확인
```cmd
python -c "import sys; print(sys.executable)"
```

## ⚡ 빠른 복사-붙여넣기 명령어

전체 과정을 한번에 실행하려면:

```cmd
mkdir vscode_ui_project
cd vscode_ui_project
python -m venv vscode_env
vscode_env\Scripts\activate
pip install PySide6
```

그 다음 `main.py` 파일을 생성하고 코드를 붙여넣은 후:

```cmd
python main.py
```