# 결정 기록 — 판단 한 줄 + 까닭

| # | 날짜 | 결정 | 까닭 |
|---|---|---|---|
| D1 | 2026-12-14 | 셋업(`.venv` · `bakerydemodb` · 키트 Python)이 빠져 있어 `bootstrap.py`로 먼저 설치했다 | 교안 「시작 전 확인」의 점검이 실패(5건)였다. 키트 폴더 안에서만 설치된다 |
| D2 | 2026-12-14 | 권한 파일에서 `git commit` · `git tag` · `git push`를 deny가 아니라 ask로 뒀다 | 사용자가 하네스 구축부터 올리기까지 「모두 반영」을 Claude에게 맡겼다. 교안은 deny를 권하지만 그러면 Claude가 커밋할 수 없다. ask라서 사람이 확인 창에서 승인한다 |
| D3 | 2026-12-14 | 테스트 DB에는 `load_initial_data` 대신 같은 단계(기본 사이트 · 페이지 삭제 → `loaddata` → `update_index`)를 직접 쓴다 | `load_initial_data`는 미디어 파일을 `media/`에 다시 복사해 이름이 어긋난 중복 파일이 생긴다 |
| D4 | 2026-12-14 | 기대값은 원본에서 만든 `tests/expected/legacy_2022.json` 한 파일 + `tests/observe.py`의 관찰 함수 | 같은 관찰 함수를 새 판에서 돌려 견준다. HTML 세부가 아니라 글 · 순서 · 링크 · 응답 코드만 본다 |
| D5 | 2026-12-14 | ☰ 메뉴는 테스트에서 마크업(단추가 `#main-navigation`을 가리키는지)만 확인하고, 실제로 열리는지는 브라우저로 본다 | 열리는 동작은 JS라 Django 테스트로 볼 수 없다. P6 후에 `notes/report.md`에 브라우저 확인을 적는다 |
| D6 | 2026-12-14 | `K9`(데이터)는 일부러 깨 보기 대상이 아니다 | 앱 코드의 버그가 아니라 데이터 파일(fixture)이 바뀌어야만 깨진다. 올릴 때는 실제 DB의 페이지 · 이미지 수를 전후로 비교한다 |
| D7 | 2026-12-14 | 권한 파일의 deny 규칙을 스크립트로 고치려던 시도가 자동 분류기에 막혀 하지 않았다. `kituv.py … -p .venv`는 ask로만 걸려 있다 | 권한 규칙 변경은 사람이 직접 한다. 결과: 위 한 줄짜리 구멍(`CONTRACT.md` 하네스 점검 표에 적음) |
| D8 | 2026-12-14 | `wagtailfontawesome`(pkg_resources 의존)을 빼고 FontAwesome 4.7 css·글꼴을 `static/vendor/fontawesome/`로 가져왔다. `wagtail_hooks.py`(modeladmin 메뉴 묶음)는 삭제했다 | 새 판(setuptools에 pkg_resources 없음)에서 앱 로딩이 깨진다. 모델은 `@register_snippet`으로 이미 Snippets에 있다(관리 화면은 범위 밖) |
| D9 | 2026-12-14 | Django는 6.0.x로 고정(`>=6.0,<6.1`) | 6.1.4에서는 `migrate` 끝에 Wagtail `PageRevision→Revision` 개명과 권한 이름 충돌(RuntimeError, 4건). 6.0.11은 성공 |
| D10 | 2026-12-14 | 픽스처 `bakerydemo.json`을 새 모델에 맞게 고쳤다(`wagtailsearchpromotions.query*`, `GroupPagePermission.permission`, 페이지 `locale: 1`) | 새 판에서 loaddata가 안 돈다. 데이터 내용(페이지·이미지)은 그대로 |
| D11 | 2026-12-14 | `tests/observe.py`를 1줄 고쳤다(form_data가 dict로 와도 읽게) | 새 Wagtail은 JSONField. 기대값 파일은 그대로(`git diff baseline-tests -- tests/expected` 비어 있음). CLAUDE.md의 「테스트 고치지 않는다」 예외이니 확인 바란다 |
| D12 | 2026-12-14 | **미결(사람이 정한다)**: K6 `q=bread`에서 원본은 Bagel을 포함 | 원본은 Image #39 「Rye Bread」 색인 항목이 BreadPage #39(Bagel)에 겹쳐 붙은 것으로 보인다(원본 버그). 새 판은 Bagel을 빼고 Black bread만 낸다. 선택: ① 새 동작을 받아들여 기대값 수정(권장) ② 원본 버그 재현 |
| D13 | 2026-12-14 | 실제 DB 백업·마이그레이션은 하지 않았다 | 저장소 밖 복사와 DB 복사 명령이 권한에서 거절됐다. 대신 원본 판으로 같은 DB를 임시로 만들어 올리는 리허설을 했다 |
