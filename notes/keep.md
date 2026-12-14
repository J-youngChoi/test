# 지킬 기능 체크리스트

한 줄 = 유저가 하는 일 → 보이는 결과. 값은 2022년 원본(태그 `legacy-start` · `.venv` · 예제 데이터)에서 실제로 확인한 것이다.
(2026-12-14, 원본 앱을 Django 테스트 클라이언트로 열어 확인. 좁은 화면 ☰는 마크업으로 확인 — K1 참고)

## 요청의 여덟 줄

| # | 유저가 하는 일 → 보이는 결과 |
|---|---|
| K1 | 메뉴: 홈 `/`의 위 메뉴에 Breads · Locations · Blog · Gallery · Contact Us · About 여섯이 이 순서로 있고 링크는 `/breads/` `/locations/` `/blog/` `/gallery/` `/contact-us/` `/about/` 이다. 모두 200. 로고는 `/`로 간다. 좁은 화면에서는 ☰ 단추(`.navbar-toggle`, `data-target="#main-navigation"`)를 누르면 `#main-navigation`이 열린다(원본: jQuery + bootstrap.js collapse) |
| K2 | 블로그 목록 `/blog/`: 글이 최신 발행일 순으로 icelandic-baking(2019-03-21) → desserts-benefits(02-24) → bread-circuses(02-14) → joy-baking-soda(02-08) → sliced-bread(02-02) → wild-yeast(01-12). 태그 단추 여덟(baking · dessert · fermentation · fire · grain · sandwich · soda · yeast)이 알파벳 순으로 보인다 |
| K3 | 블로그 태그: `/blog/tags/yeast/`를 열면 wild-yeast · bread-circuses · joy-baking-soda 셋만 남는다(`/blog/tags/fire/` → bread-circuses만). 없는 태그 `/blog/tags/nope/`는 302로 `/blog/`로 돌아간다 |
| K4 | 빵: `/breads/bagel/`에 Origin `Polish/Ashkenazi Jewish` · Type `Yeast bread`가 보인다. 목록 `/breads/`은 빵 11개를 보여 주고 각 빵 링크는 `/breads/<slug>/` |
| K5 | 매장: `/locations/wellington/`에 Opening hours — `MON : 8 a.m. - 6 p.m.` · `TUES : Closed` · `WED : 9 a.m. - 6 p.m.` · `THUR : 9 a.m. - 6 p.m.` · `FRI : 9 a.m. - 6 p.m.` · `SAT : 7 a.m. - 1 p.m.` · `SUN : Closed`. 영업 상태 문구는 지금 열었으면 `This location is currently open`, 아니면 `Sorry, this location is currently closed`(시각에 따라 바뀜 — 시각을 고정해 확인). 목록 `/locations/`에 매장 여섯(akranes · new-york · hofn · reykjavik · wellington · london) |
| K6 | 검색: `/search/?q=bread`는 글 4(bread-circuses · icelandic-baking · joy-baking-soda · sliced-bread) · 빵 2(bagel · black-bread)를 링크로 보여 준다. 없는 말(`q=zzzz`)은 `No results found` |
| K7 | 문의: `/contact-us/`에 필드 subject · your_name · your_email · purpose(Comment/Question/Feedback) · body를 채워 POST하면 `Thanks! We've received your message and will get back to you shortly.` 감사 화면이 뜨고, 제출이 DB에 한 건 남는다 |
| K8 | 외부 연동 API: `/api/v2/pages/`는 `meta.total_count` 30, `items[]`마다 `id` · `meta{type, detail_url, html_url, slug, first_published_at, locale}` · `title`. 첫 항목은 id 60 `base.HomePage` "Welcome to the Wagtail Bakery!". `/api/v2/images/`도 200 |
| K9 | 데이터: DB의 페이지 31(루트 포함) · 이미지 37이 그대로다 |

## 화면을 둘러보며 더한 것(요청에 없던 기능)

| # | 유저가 하는 일 → 보이는 결과 |
|---|---|
| K10 | 갤러리 `/gallery/`: 제목 Gallery, 그림 묶음(Breads 1~6 등)과 캡션이 보인다 |
| K11 | 소개 `/about/`: `Welcome to the Wagtail Demo Site!`로 시작하는 본문이 보인다 |
| K12 | 사이트맵 `/sitemap.xml` 200, 홈 `/`의 제목은 `Welcome to the Wagtail Bakery!` |
| K13 | 빵 목록 페이지 나눔: `/breads/?page=2`는 200(잘못된 쪽 번호도 오류 없이 200) |
| K14 | 문서·이미지 API: `/api/v2/documents/` 200(빈 목록), `/api/v2/images/` 200 |
