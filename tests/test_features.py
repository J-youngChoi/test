"""기능 중심 테스트 — notes/keep.md의 줄 하나가 테스트 하나(이름이 test_kN_…).

지키는 것은 「옳은 동작」이 아니라 「지금 동작」(2022년 원본)이다. 기대값은 tests/expected/legacy_2022.json —
원본이 실제로 낸 출력이다. 원본의 버그는 「원본 버그」로 표시만 하고 지킨다.
구조: Given(데이터 — BakeryTestCase가 예제 데이터를 넣는다) → When(화면 요청) → Then(보이는 결과).
"""
from . import observe as o


class FeatureTests(o.BakeryTestCase):

    # 기능: 홈과 위 메뉴로 모든 화면에 간다 — 메뉴 여섯의 이름 · 순서 · 링크 (K1)
    def test_k1_menu_links(self):
        got = o.observe_menu(self.client)  # When
        exp = self.expected['menu']
        self.assertEqual(got['status'], 200)  # Then
        self.assertEqual(got['h1'], exp['h1'])
        self.assertEqual(got['title'], exp['title'])
        self.assertEqual(got['logo'], exp['logo'])
        self.assertEqual(got['menu'], exp['menu'])
        self.assertEqual(o.observe_menu_status(self.client, list(self.expected['menu_status'])),
                         self.expected['menu_status'])

    # 기능: 좁은 화면에서 ☰ 단추를 누르면 메뉴가 열린다 — 단추가 메뉴(#main-navigation)를 가리킨다 (K1)
    # 열리는 동작 자체는 브라우저에서만 보인다(화면 확인은 notes/report.md).
    def test_k1_menu_toggle_markup(self):
        got = o.observe_menu(self.client)
        self.assertTrue(got['toggle']['present'])
        self.assertEqual(got['toggle']['target'], self.expected['menu']['toggle']['target'])

    # 기능: 블로그 글 목록은 최신 발행일 순이고 태그 단추가 알파벳 순으로 보인다 (K2)
    def test_k2_blog_order_and_tags(self):
        got = o.observe_blog_index(self.client)
        exp = self.expected['blog_index']
        self.assertEqual(got['status'], 200)
        self.assertEqual(got['posts'], exp['posts'])
        self.assertEqual(got['tags'], exp['tags'])  # 원본 버그: 태그 링크가 끝 슬래시 없이 /blog/tags/x

    # 기능: 태그를 누르면 그 태그의 글만 남고, 없는 태그는 블로그 목록으로 돌아간다 (K3)
    def test_k3_blog_tag_filter(self):
        for tag in o.TAG_SLUGS:
            with self.subTest(tag=tag):
                self.assertEqual(o.observe_blog_tag(self.client, tag), self.expected['blog_tags'][tag])

    # 기능: 빵마다 원산지와 종류가 보인다 (K4)
    def test_k4_bread_origin_and_type(self):
        for slug, exp in self.expected['breads'].items():
            with self.subTest(bread=slug):
                self.assertEqual(o.observe_bread(self.client, slug), exp)

    # 기능: 빵 목록은 빵 11개를 순서대로 보여 주고 쪽 번호가 틀려도 오류가 없다 (K4 · K13)
    def test_k4_k13_breads_index(self):
        self.assertEqual(o.observe_breads_index(self.client), self.expected['breads_index'])

    # 기능: 매장의 영업시간과 영업 상태 문구(시각을 고정해 확인) (K5)
    def test_k5_location_hours_and_status(self):
        for slug, moments in self.expected['locations'].items():
            for name, exp in moments.items():
                with self.subTest(location=slug, moment=name):
                    got = o.observe_location(self.client, slug, o.FIXED_MOMENTS[name])
                    self.assertEqual(got, exp)

    # 기능: 매장 목록에 매장 여섯이 보인다 (K5)
    def test_k5_locations_index(self):
        self.assertEqual(o.observe_locations_index(self.client), self.expected['locations_index'])

    # 기능: 검색하면 맞는 글 · 빵 · 매장이 나오고, 없는 말은 「No results found」 (K6)
    def test_k6_search(self):
        for q, exp in self.expected['search'].items():
            with self.subTest(q=q):
                # 원본 버그: 빵 결과 라벨은 「Bread 이름」(쌍점 없음), 글은 「Blog post: …」
                self.assertEqual(o.observe_search(self.client, q), exp)

    # 기능: 문의를 보내면 감사 화면이 뜨고 제출이 한 건 남는다 (K7)
    def test_k7_contact_form(self):
        self.assertEqual(o.observe_contact(self.client), self.expected['contact'])

    # 기능: 외부 연동 API /api/v2/pages/ 응답의 항목 이름과 값이 그대로다 (K8)
    def test_k8_api_pages(self):
        got = o.observe_api_pages(self.client)
        self.assertEqual(got['status'], 200)
        self.assertEqual(got['json'], self.expected['api_pages']['json'])

    # 기능: DB의 페이지와 이미지가 그대로다 (K9)
    def test_k9_data_counts(self):
        got = o.observe_data()
        exp = self.expected['data']
        self.assertEqual((got['pages'], got['images']), (31, 37))
        self.assertEqual(got, exp)

    # 기능: 갤러리 · 소개 · 홈 · 문의 화면의 글이 그대로다 (K10 · K11 · K12)
    def test_k10_k11_k12_pages_text(self):
        for url, exp in self.expected['pages_text'].items():
            with self.subTest(url=url):
                self.assertEqual(o.observe_page_text(self.client, url), exp)

    # 기능: 사이트맵이 같은 주소 목록을 낸다 (K12)
    def test_k12_sitemap(self):
        self.assertEqual(o.observe_sitemap(self.client), self.expected['sitemap'])

    # 기능: 이미지 API와 문서 API가 그대로다 (K14)
    def test_k14_images_and_documents_api(self):
        self.assertEqual(o.observe_api_images(self.client), self.expected['api_images'])
        self.assertEqual(o.observe_documents_api(self.client), self.expected['api_documents'])
