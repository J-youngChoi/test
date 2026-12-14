# 차이 분석 — 2022 원본(Wagtail 2.16.3 · Django 4.0.10 · Python 3.10) → Wagtail 8.1 · Django 6 · Python 3.12

2026-12-14 작성. 코드는 고치지 않고 읽기만 했다. 근거는 파일:줄 또는 PyPI 메타데이터(`pypi.org/pypi/wagtail/8.1/json`).
「확인」= 직접 읽거나 조회한 것, 「추측」= 올려 보기 전에는 모르는 것.

Wagtail 8.1의 요구(PyPI `requires_dist`, 확인): Python ≥3.11 · Django ≥5.2 · django-modelcluster ≥6.5,<7 · django-taggit ≥5,<7 · django-treebeard ≥4.8,<6 · djangorestframework ≥3.18 · django-ninja · modelsearch ≥1.3.2 · django-tasks · Pillow ≥9.1 · Willow[heif] ≥1.11.

## 1. 패키지(막는 것)

| # | 막는 것 | 근거 | 확인 |
|---|---|---|---|
| G1 | `Django>=4.0,<4.1`이 Django 5.2/6을 막는다 | requirements/base.txt:1 | 확인 |
| G2 | `wagtail>=2.16,<2.17`이 8.1을 막는다 | requirements/base.txt:3 | 확인 |
| G3 | Python 3.10 → Wagtail 8.1은 Python ≥3.11 | PyPI `requires_python` | 확인 |
| G4 | `wagtailfontawesome>=1.1.3,<1.2` — 2.x용 앱. 8.1과 맞는 판이 있는지, 없으면 대체가 필요한지 | requirements/base.txt:4, settings/base.py:65, templates/includes/head.html:30-31 | 추측(설치해 봐야 안다) |
| G5 | `django-debug-toolbar>=3.2,<4` — Django 6 지원 판이 아님 | requirements/base.txt:5, settings/base.py:66,78, urls.py:5,24 | 추측 |
| G6 | `django-dotenv==1.4.1` — `dotenv.read_dotenv` 사용. Django 6에서 도는지 불명 | requirements/base.txt:2, wsgi.py:12-16 | 추측 |
| G7 | production.txt의 `uwsgi` · `psycopg2` · `whitenoise>=5,<5.1` · `boto3==1.9` · `elasticsearch==5.5.3` · `django-storages<1.9` 등 2019~2022년 고정 | requirements/production.txt | 확인(실행 대상 아님 — 운영 배포용) |
| G8 | 설치 목록에서 Pillow가 Wagtail 2.16의 `<10` 제약에 묶여 Python 3.12용 휠이 없다 | setup/lock-2022.txt | 확인 |

## 2. 코드(깨지는 것)

| # | 깨지는 것 | 근거 | 확인 |
|---|---|---|---|
| G9 | `wagtail.core.*` 경로가 `wagtail.*`로 옮겨졌고 옛 경로는 5.0~6.0에서 제거 | base/models.py:16-17, base/blocks.py:3, blog/models.py:14-15, breads/models.py:10-11, locations/models.py:9,11, search/views.py:5, base/templatetags/navigation_tags.py:3, base/management/commands/load_initial_data.py:8, urls.py:9, settings/base.py:60(`wagtail.core` 앱) | 확인 |
| G10 | `wagtail.admin.edit_handlers` → `wagtail.admin.panels`. `StreamFieldPanel` · `ImageChooserPanel` · `SnippetChooserPanel`은 `FieldPanel`로 통합되어 제거 | base/models.py:8-20,60,129,130,253,261,265,320,321,356,357; blog/models.py:13,16,18,38,82,83,156; breads/models.py:7,14,127,128,174; locations/models.py:10,13,123,169,170 | 확인 |
| G11 | `wagtail.contrib.modeladmin`이 별도 패키지로 빠졌다(wagtail-modeladmin) — 관리 화면용이라 범위 밖이지만 앱 로딩에는 걸린다 | base/wagtail_hooks.py:1, settings/base.py:57 | 확인(제거 시점은 문서로 확인 필요 → 추측) |
| G12 | `StreamField(...)`에 `use_json_field` 없이 쓰는 스트림 필드 다섯 — 3.0 이후 JSON 저장이 기본이고 옛 마이그레이션의 `StreamField` 직렬화가 문제 | base/models.py:124,174,306,350; blog/models.py:~72; breads/models.py:~118; locations/models.py:~160 및 migrations 36곳 | 추측 |
| G13 | `wagtail.search` 앱 · `wagtail.search.backends.database` · `Query`(`wagtail.search.models`) — 8.x에서 `modelsearch`로 분리된 것으로 보임 | settings/base.py:53,181; search/views.py:6,25-27; blog/models.py:17; breads/models.py:12; locations/models.py:12; base/models.py:20 | 추측(8.1 문서의 Upgrade considerations 확인 필요) |
| G14 | `wagtail.contrib.search_promotions` · `wagtail.contrib.simple_translation` · `wagtail.locales` · `wagtail.contrib.redirects` 등 앱 이름 변화 여부 | settings/base.py:44-59 | 추측 |
| G15 | 검색: DB 검색은 필드 단위 검색이 안 돼 모델 셋을 하드코딩. 8.x 검색 백엔드가 달라지면 결과(K6)가 바뀐다 | search/views.py:23-40 | 추측 |
| G16 | `django.conf.urls`/`url()` 대신 `path()`를 이미 써서 Django 쪽 URL은 괜찮다. 그러나 `from wagtail.core import urls`가 `wagtail.urls`로 | urls.py:9,41 | 확인 |
| G17 | `DEFAULT_AUTO_FIELD = AutoField`로 고정 — 새 판의 마이그레이션 변경(필드 옵션)이 DB 변경을 만들 수 있음 | settings/base.py:91 | 확인(영향은 추측) |
| G18 | `LocationPage.is_open`이 `datetime.now()`(시간대 없음) 사용 — Django 6/Wagtail과 무관하게 동작하지만, 테스트에서 시각을 고정해야 한다 | locations/models.py:185-198 | 확인 |
| G19 | 상태 문구가 시각에 따라 바뀌어 기능 테스트가 흔들릴 수 있다(K5) | 같은 위치 | 확인 |
| G20 | `settings/production.py`의 `elasticsearch5` 백엔드는 8.x에 없다 | settings/production.py:54 | 확인(운영용이라 실행 범위 밖) |
| G21 | `load_initial_data`가 2.16 API(`Page.add_child`, `StreamField` JSON 입력 등)에 기댄다 — 새 판에서 데이터를 다시 넣을 일이 있으면 깨질 수 있다 | base/management/commands/load_initial_data.py | 추측 |

## 3. 템플릿 · 프런트

| # | 깨지는 것 | 근거 | 확인 |
|---|---|---|---|
| G22 | jQuery 1.12.4 · bootstrap.js 3.3.7 (지원 종료) | templates/base.html:42-43 | 확인 |
| G23 | ☰ 메뉴 접기가 bootstrap.js의 `data-toggle="collapse"`에 의존(K1) | templates/includes/header.html:8 | 확인 |
| G24 | 하위 메뉴 `data-toggle="dropdown"`도 bootstrap.js 의존 | templates/tags/top_menu.html (`caret-custom dropdown-toggle`) | 확인 |
| G25 | IE8용 html5shiv · respond | templates/includes/head.html:46-47, static/js/ | 확인 |
| G26 | FontAwesome 글꼴 아이콘(`fa fa-*`) — wagtailfontawesome 앱이 css를 내준다 | templates/includes/footer.html:9-27, tags/breadcrumbs.html:11, includes/head.html:30-31 | 확인 |
| G27 | 템플릿 태그 `wagtailcore_tags`(pageurl, richtext 등) 이름은 유지되는 쪽이지만 `{% load wagtailimages_tags %}`/`image` 태그 인자 변경 가능 | templates/** | 추측 |

## 4. 데이터

| # | 위험 | 근거 | 확인 |
|---|---|---|---|
| G28 | 2.16 → 8.1 마이그레이션 사이 `wagtailcore`에 큰 스키마 변경(로케일 · 번역 · 워크플로 · 스트림 JSON 등)이 쌓여 있다. 한 번에 올리면 데이터 마이그레이션이 한 번에 돈다 | wagtail 릴리스 노트 | 추측 |
| G29 | `bakerydemodb`는 SQLite. 백업 후 올리고, 페이지 31 · 이미지 37 유지를 확인해야 한다 | settings/base.py:116-121, notes/keep.md K9 | 확인 |
| G30 | 앱 마이그레이션(base/blog/breads/locations)이 옛 `wagtail.core` · `StreamField` 경로를 참조하므로 마이그레이션 파일을 같이 고쳐야 할 수 있다(36곳) | */migrations/*.py | 확인(grep 36건), 해결책은 추측 |

## 5. 내 체크리스트(notes/keep.md)별 위험

| 기능 | 위험 | 연결된 줄 |
|---|---|---|
| K1 메뉴 | 높음 — ☰가 jQuery/bootstrap.js에 의존 | G22-G24, G9 |
| K2·K3 블로그 · 태그 | 중간 — RoutablePage · taggit · ClusterTaggableManager 새 판 | G9, G12, taggit 5~6 |
| K4 빵 | 낮음~중간 — 스냅샷 · 팬널 import | G9, G10 |
| K5 매장 | 중간 — 시각 의존 | G18, G19 |
| K6 검색 | 높음 — 검색 앱 분리 가능성 | G13, G15 |
| K7 문의 | 중간 — `wagtail.contrib.forms` 이동 | G9 |
| K8 API | 중간 — API 응답 모양(`meta` 항목) 새 판에서 바뀔 수 있음 | G2, API 버전 |
| K9 데이터 | 높음 — 한 번에 큰 마이그레이션 | G28-G30 |
| K10~K14 | 낮음~중간 | G26, G27 |
