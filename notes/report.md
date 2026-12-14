# 전후 비교 보고 (2026-12-14)

결론: 코드·의존성·프런트는 목표 판(Python 3.12 · Wagtail 8.1.1 · Django 6.0.11)으로 올렸고 테스트 15개 중 14개 통과. **K6 한 줄은 사람의 결정 대기(D12)**, **실제 DB(`bakerydemodb`)는 아직 올리지 않았다(D13)**.

| 확인 | 명령 / 방법 | 결과 |
|---|---|---|
| 판 | `.venv312 -m pip show wagtail django` · `--version` | Wagtail 8.1.1 · Django 6.0.11 · Python 3.12.16, `pip check` 깨끗 |
| 점검 | `manage.py check` · `makemigrations --check --dry-run` | 이슈 0 · No changes (새 마이그레이션 base 0007, blog 0004 포함) |
| 기능 테스트 | `.venv312 manage.py test tests` | `Ran 15 tests … FAILED (failures=1)` — K6 `q='bread'`만 실패 |
| 기대값 | `git diff baseline-tests -- tests/expected` | 변경 없음 |
| 데이터 | 원본 판으로 만든 임시 DB를 새 판으로 `migrate` | 페이지 31 · 이미지 37 · 제출 1 전후 동일 (리허설, 실제 DB 아님) |
| 화면(☰) | 크롬, 폭 500px, 임시 DB 서버 | ☰ 누르면 열림(`aria-expanded=true`), 다시 누르면 닫힘. `window.jQuery` 없음, 콘솔 오류 0 |
| 아이콘 | 같은 화면 | `.fa`의 font-family = FontAwesome |

직접 확인할 것: 실제 DB 올리기(아래), K6 결정.
실제 DB 올리기 순서(명령 창): 서버 끄고 → `Copy-Item bakerydemodb ..\bakerydemodb.before` → `.\.venv312\Scripts\python.exe manage.py migrate` → `manage.py update_index` → 페이지 31 · 이미지 37 확인.
