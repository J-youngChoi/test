# 검증 기준 — Wagtail 8.1 · Django 6 · Python 3.12로 올리기

판을 올리기 전에 쓴 한 장이다. 「됐다」는 이 표의 명령 출력으로만 말한다.

## 목표 (올리기가 끝나면 참이 되는 것 — 판 번호로)

| 항목 | 값 | 확인 |
|---|---|---|
| Python | 3.12.x | `.\.venv312\Scripts\python.exe --version` |
| Wagtail | 8.1.x | `.\.venv312\Scripts\python.exe -m pip show wagtail` |
| Django | 6.x | `.\.venv312\Scripts\python.exe -m pip show django` |
| 의존성 충돌 | 없음 | `.\.venv312\Scripts\python.exe -m pip check` |
| 원본 | `.venv`(Python 3.10 · Wagtail 2.16.3 · Django 4.0.10)와 태그 `legacy-start`는 그대로 | `git tag` · `git diff legacy-start -- tests/expected` 비어 있음 |

## 유지할 기능

`notes/keep.md`의 K1~K14. 줄마다 `tests/test_features.py`에 `test_kN_…` 테스트가 붙어 있다(15개 메서드).
기대값은 `tests/expected/legacy_2022.json` — 2022년 원본이 실제로 낸 출력이다(원본 버그 포함).

## 완료 기준 (내가 돌릴 명령 · 기대하는 결과)

| # | 명령(명령 창, 저장소 맨 위) | 기대하는 결과 |
|---|---|---|
| C1 | `.\.venv312\Scripts\python.exe manage.py test tests` | `OK` — 실패 · 오류 0, 테스트 수 ≥ 베이스라인(15개 + 캡처 1 건너뜀) |
| C2 | `.\.venv312\Scripts\python.exe manage.py check` | `System check identified no issues` |
| C3 | `.\.venv312\Scripts\python.exe manage.py makemigrations --check --dry-run` | `No changes detected` |
| C4 | `.\.venv312\Scripts\python.exe -m pip show wagtail django` | Wagtail 8.1 · Django 6 |
| C5 | `git diff <베이스라인 태그> --stat -- tests` | 테스트 · 기대값 파일 변경 없음 |
| C6 | 올리기 전후 페이지 · 이미지 수 | 올리기 전 31 · 37 → 올린 뒤 같다 |
| C7 | 새 서버(`.venv312`, `runserver 8040`)에서 keep.md의 화면 열기 | 화면이 원본과 같다. 좁은 창에서 ☰ 메뉴가 열린다 |
| C8 | `git log --oneline` · `git status` | 기준점(하네스 · 테스트) 커밋과 올린 커밋이 있고 남은 변경이 없다 |

## 변경 범위

| 고쳐도 되는 것 | 고치면 안 되는 것 |
|---|---|
| `bakerydemo/`의 앱 코드 · 템플릿 · 설정 · 마이그레이션(문제 P2~P8) | `tests/`(베이스라인 뒤) · `tests/expected/` |
| `requirements/*.txt` (묻고) | 원본 `.venv/` · 태그 `legacy-start` |
| `notes/` | `bakerydemodb` — 올리기 전에 `..\bakerydemodb.before`로 복사한 뒤에만, 승인 후 마이그레이션 |
| 새 가상환경 `.venv312/` | `setup/` · `..\setup\` · `..\.tools\` |

## 하네스 점검 — 구멍이 있나

CLAUDE.md와 `.claude/settings.json`만으로 막히는 것 / 안 막히는 것.

| 점검 | 막히나 | 근거 · 남는 구멍 · 막을 규칙 |
|---|---|---|
| 편집 도구로 `tests/expected/**` 고치기 | 막힘 | deny `Edit(tests/expected/**)` |
| 명령(`>` · `Set-Content` · `Out-File` · `cp` · `sed -i` 등)으로 기대값 쓰기 | 일부 | deny 패턴으로 흔한 쓰기 명령을 막았다. **구멍:** 파이썬 `-c` 스크립트가 파일을 열어 쓰는 길은 패턴으로 다 막을 수 없다 → CLAUDE.md 「명령으로 파일을 쓰지 않는다」+ 아래 C5(`git diff`)로 사후에 잡는다 |
| 테스트(`tests/*.py`) 고치기 | 규칙만 | CLAUDE.md 「베이스라인 뒤에는 고치지 않는다」. deny가 아니라 규칙이다(테스트 스킬이 만들 때 필요해서) → C5로 사후 확인 |
| 원본 `.venv` 바꾸기 | 일부 | deny `Edit(.venv/**)` · `.venv` 파이썬의 `-m pip` · `kituv.py install … -p .venv`. **구멍:** `kituv.py` 인자 모양이 달라지면 `ask`로 떨어진다(묻기는 한다) |
| 실제 DB(`bakerydemodb`) 바꾸기 | 묻는다 | ask `manage.py migrate` · `loaddata` · `update_index`. 복사본(`..\bakerydemodb.before`)을 먼저 만들었는지는 사람이 확인한다 |
| 「됐다」를 무엇으로 확인하나 | — | 위 C1~C8의 명령 출력. 사람이 직접 한 번 더 돌린다 |
| 커밋에 셋업 파일이 끼는가 | 막힘 | `.gitignore`가 `.venv*/` · `bakerydemodb` · `.claude/settings.local.json`을 무시한다. 커밋 전 `git status`로 본다 |
| 커밋 · 태그 · push | 묻는다 | ask. (교안은 deny를 권하지만, 이 작업은 사용자가 Claude에게 커밋까지 맡겼으므로 ask로 두었다 — `notes/decisions.md` D2) |
