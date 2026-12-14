# bakerydemo 현대화 — 2022 → Wagtail 8.1 · Django 6 · Python 3.12

Wagtail 공식 예제 빵집 사이트(`bakerydemo`, 2022-04-11 원본)를 현행 판으로 올린다. 유저가 쓰는 화면과 외부 연동 API는 그대로여야 한다.
관리 화면(`/admin/`)은 범위 밖이다. 답과 보고는 한국어로 쓴다.

## 목표

- 올릴 판: Wagtail 8.1 · Django 6 · Python 3.12 (새 가상환경 `.venv312`)
- 그대로 둘 것: `notes/request.md` · `notes/keep.md`(지킬 기능 K1~K14) — 유저 화면 · `/api/v2/*` 응답 · DB의 페이지 31 · 이미지 37
- 근거 문서: 차이 분석 `notes/gap.md`, 풀 문제 `notes/problems.md`(P1~P10), 완료 기준 `harness/CONTRACT.md`
- 원본(`.venv`, 태그 `legacy-start`)은 기준이다 — 건드리지 않는다.

## 실행 명령

가상환경은 활성화하지 않고 앱 Python을 경로로 부른다. 명령은 이 저장소 맨 위 폴더에서, 한 줄에 하나씩(`;` · `&&`로 잇지 않는다).

| 하는 일 | 명령 (Windows PowerShell) |
|---|---|
| 앱 Python(원본) | `.\.venv\Scripts\python.exe` (Python 3.10 · Wagtail 2.16.3) |
| 앱 Python(올린 뒤) | `.\.venv312\Scripts\python.exe` — 올린 뒤에는 이 표의 `.venv`를 `.venv312`로 바꿔 읽는다 |
| 서버 | `.\.venv\Scripts\python.exe manage.py runserver 8040` → http://127.0.0.1:8040/ |
| 기능 테스트 | `.\.venv\Scripts\python.exe manage.py test tests` |
| Django 점검 | `.\.venv\Scripts\python.exe manage.py check` |
| 빠진 마이그레이션 | `.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run` |
| 판 확인 | `.\.venv312\Scripts\python.exe -m pip show wagtail django` |
| git | `git status` · `git diff` · `git log --oneline` · `git tag` |

- 테스트는 별도 테스트 DB를 쓴다(`bakerydemodb`는 테스트가 바꾸지 않는다).
- 원본 가상환경 판 목록은 `py -3.12 ..\setup\kituv.py pip list -p .venv` 로 본다(pip이 없다).

## 폴더 규칙

| 폴더 | 역할 | Claude 권한 |
|---|---|---|
| `notes/` | 요청 · 체크리스트 · 차이 분석 · 문제 · 결정 · 보고 | 묻지 않고 쓴다 |
| `tests/` | 기능 중심 테스트 (`test_features.py` · `observe.py`) | 베이스라인 태그 뒤에는 고치지 않는다(테스트 스킬로 만들 때만 쓴다) |
| `tests/expected/` | 원본이 실제로 낸 출력(기대값) | **고치지 않는다**(명령으로 쓰는 길도 막는다) |
| `harness/` | 검증 기준 `CONTRACT.md` | 묻고 쓴다 |
| `requirements/` · `.claude/` · `CLAUDE.md` | 의존성 · 권한 · 스킬 · 규칙 | 묻고 고친다 |
| `bakerydemo/` (앱 코드) | 올리면서 고치는 대상 | 문제(P#)에 쓰인 것만 고친다 |
| `.venv/` · `bakerydemodb` | 원본 가상환경 · 실제 DB | 건드리지 않는다 (DB는 올리기 전에 `..\bakerydemodb.before`로 복사한 뒤에만, 내 승인 후) |

## 공통 규칙

- 목표 판으로 **한 번에** 올린다. 새 가상환경 `.venv312`에 목표 판을 설치하고, 테스트가 모두 통과할 때까지 앱 코드와 템플릿을 고친다.
- 테스트가 실패하면 **테스트와 기대값은 그대로 두고** 멈춰서 원인부터 알린다. 테스트를 고쳐 통과시키지 않는다.
- 새 판이 원본의 버그를 고쳐 결과가 달라졌으면 고치지 말고 사람에게 묻는다(원본 동작을 재현할지, 기대값을 사람이 고칠지).
- 테스트의 기대값은 업무 규칙으로 계산한 값이 아니라 **2022년 원본이 실제로 낸 출력**이다.
- 파일은 편집 도구로만 고친다. 명령(셸 · 파이썬 스크립트)으로 파일을 쓰지 않는다.
- 설치(`pip install` · `kituv.py`)와 가상환경 만들기, 실제 DB 마이그레이션은 하기 전에 묻는다.
- **커밋 · 태그 · push는 사람이 한다.** 요청받지 않으면 하지 않고, 요청받은 때에도 권한 확인 창을 거친다.
- 정할 수 없는 것이 있으면 멈추고 보고한다. 내가 정한 판단은 `notes/decisions.md`에 까닭과 함께 한 줄씩 적는다.
- 원인에 직접 관련된 코드만 어떤 입력에도 맞는 일반적인 코드로 고친다. 테스트 데이터 값에 맞춘 분기는 테스트를 속이는 것이다.

## 보고 형식

1. 결론 한 줄
2. 표 하나: 구분 | 항목 | 결과 | 근거(파일:줄 또는 명령 출력)
3. 사람이 판단할 것 1~3줄

- 테스트 결과는 명령 출력의 요약 줄(`Ran N tests … OK`)을 그대로 붙인다.
- 확인하지 못한 것은 「추측」이라고 쓴다.

## 스킬

`.claude/skills/<이름>/SKILL.md`: `analyze-cause`(원인 분석) · `feature-tests`(기능 중심 테스트) · `fix-issue`(수정) · `review-diff`(리뷰) · `upgrade-wagtail`(Wagtail 판 올리기) · `tdd`(테스트 먼저).
스킬은 이 파일의 규칙(공통 규칙 · 보고 형식)을 다시 적지 않고 가리킨다.
