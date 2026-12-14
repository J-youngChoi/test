# 풀 문제 — Wagtail 8.1 · Django 6 · Python 3.12로 올리기

notes/gap.md에서 올리기를 막는 줄과 notes/keep.md의 기능을 깨뜨릴 수 있는 줄만 골랐다. 문제 하나에 넷(문제 · 근거 · 완료 상태 · 확인 방법).

| # | 문제 | 근거 | 완료 상태 | 확인 방법 |
|---|---|---|---|---|
| P1 | 의존성 제약이 올리기를 막는다(Django<4.1, wagtail<2.17, 낡은 보조 패키지, Python 3.10) — 서로 얽혀 함께 풀어야 한다 | G1-G8 | 새 가상환경(.venv312, Python 3.12)에 Wagtail 8.1 · Django 6이 깔리고 `pip check`가 깨끗하다 | `.\.venv312\Scripts\python.exe -m pip show wagtail django` · `-m pip check` |
| P2 | 코드가 옛 import · 패널 이름을 쓴다(wagtail.core, edit_handlers, *ChooserPanel, StreamFieldPanel) | G9, G10, G16 | 앱이 새 판에서 로드된다 | `manage.py check` 오류 0 |
| P3 | 앱 로딩 설정이 옛 앱 이름 · 제거된 앱을 가리킨다(wagtail.core, modeladmin, search 앱 등) | G11, G13, G14, G20 | `INSTALLED_APPS`가 새 판의 이름이다 | `manage.py check` · `makemigrations --check --dry-run` |
| P4 | 마이그레이션과 StreamField 저장 방식 | G12, G17, G28, G30 | 빈 DB 마이그레이션과 복사한 실제 DB 마이그레이션이 모두 돈다 | `manage.py migrate` 성공 · `makemigrations --check --dry-run` 변경 없음 |
| P5 | 검색(K6)이 새 판의 검색 모듈에서 같은 결과를 낸다 | G13, G15 | `/search/?q=bread`가 글 4 · 빵 2를 낸다 | 테스트 · 화면 |
| P6 | 지원 끝난 프런트(jQuery 1.12 · bootstrap.js 3.3 · html5shiv · respond)와 ☰ 메뉴(K1) | G22-G25 | ☰ 메뉴가 jQuery 없이(또는 새 판으로) 열린다 | 좁은 창에서 ☰ → 메뉴 열림 · 템플릿에 옛 JS 참조 없음 |
| P7 | FontAwesome 글꼴 아이콘이 새 판에서도 나온다 | G4, G26 | 푸터 · 빵부스러기 아이콘이 그대로 보인다 | 화면 · css 200 |
| P8 | 개발용 보조(debug-toolbar · dotenv)가 Django 6에서 돈다 | G5, G6 | 서버가 켜지고 `/` 200 | `runserver` |
| P9 | 시각 의존(K5)과 데이터(K9)를 올리기 전후로 같이 지킨다 | G18, G19, G29 | 시각 고정 테스트 통과, 페이지 31 · 이미지 37 유지 | 테스트 · 올리기 전후 수 비교 |
| P10 | 테스트가 0개다 | (저장소에 tests 없음) | keep.md의 줄마다 기능 중심 테스트가 있고 지금 판에서 통과한다 | `manage.py test` |

## 올리지 않은 줄
- G7, G20(production 배포용 패키지): 실행 범위 밖. 필요하면 별도 작업.
- G21(load_initial_data): 실제 DB를 직접 올리므로 데이터를 다시 넣지 않는다. 막히면 재검토.
- G27(템플릿 이미지 태그 인자): 올려 보고 깨지면 P2/P10으로 다룬다.
