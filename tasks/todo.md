# TODO

## macOS 지원

tkinter, pystray, Pillow, PyInstaller는 macOS에서도 동작하므로 앱을 새로 만들지 않고 Windows 전용 부분만 플랫폼별로 나눈다.
빌드와 동작 확인은 Mac에서만 가능하다(PyInstaller는 크로스 빌드를 지원하지 않음).

### Windows에서 미리 할 수 있는 것
- [ ] Windows API 호출을 한 모듈(예: `src/platform_win.py`)로 모으고, macOS에서는 아무것도 하지 않는 대체 구현을 둔다
  - `main.py`: `SetCurrentProcessExplicitAppUserModelID`
  - `manager.py`, `sticker.py`: 작업표시줄 표시(`WS_EX_APPWINDOW`), 창 아이콘(`WM_SETICON`)
  - `sticker.py`: 둥근 모서리(`CreateRoundRectRgn`/`SetWindowRgn`), 최소화·복원(`ShowWindow`)
- [ ] 저장 위치: `storage.py`, `single_instance.py`의 `%APPDATA%`를 macOS에서는 `~/Library/Application Support/Knotticker`로
- [ ] 중복 실행 방지와 종료 신호(`single_instance.py`): Win32 mutex/event 대신 macOS에서는 파일 잠금(`fcntl.flock`)과 다른 신호 방식으로
  - 설치 프로그램(`installer/knotticker.iss`)의 종료 신호 이름 규칙은 Windows 전용으로 유지
- [ ] Windows에서 회귀가 없는지 확인 (빌드, 설치, 작업표시줄, 둥근 모서리, 중복 실행 방지)

### Mac에서 해야 하는 것
- [ ] pystray와 tkinter가 둘 다 메인 스레드를 요구하는 문제 확인 및 구조 조정
- [ ] 테두리 없는 창(`overrideredirect`)이 키보드 입력과 포커스를 제대로 받는지 확인
- [ ] 단어 이동(`src/word_nav.py`): macOS의 Option+←/→에서도 의도대로 멈추는지 확인
- [ ] 둥근 모서리와 Dock 아이콘 처리 방법 결정
- [ ] PyInstaller로 `.app` 빌드, `.icns` 아이콘 준비, `.dmg` 패키징을 `build.py`에 추가
- [ ] 서명/공증 여부 결정 (Apple Developer 연 $99, 안 하면 처음 실행 때 우클릭 → 열기 필요)
