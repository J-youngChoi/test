"""기대값 캡처 — 2022년 원본(태그 legacy-start · .venv)에서 딱 한 번 돌려 tests/expected/legacy_2022.json을 만든다.

    $env:CAPTURE_EXPECTED='1'; .\.venv\Scripts\python.exe manage.py test tests.capture

환경 변수가 없으면 건너뛴다. 기대값을 만든 뒤에는 다시 돌리지 않는다(기대값은 고치지 않는다).
"""
import json
import os
import unittest

from . import observe as o


@unittest.skipUnless(os.environ.get('CAPTURE_EXPECTED') == '1', '기대값 캡처는 원본에서 한 번만')
class Capture(o.BakeryTestCase):
    def test_capture(self):
        c = self.client
        out = {}
        out['menu'] = o.observe_menu(c)
        out['menu_status'] = o.observe_menu_status(c, [m[1] for m in out['menu']['menu']] + [out['menu']['logo'][1]])
        out['blog_index'] = o.observe_blog_index(c)
        out['blog_tags'] = {t: o.observe_blog_tag(c, t) for t in o.TAG_SLUGS}
        idx = o.observe_breads_index(c)
        out['breads_index'] = idx
        out['breads'] = {l.strip('/').split('/')[-1]: o.observe_bread(c, l.strip('/').split('/')[-1]) for l in idx['links']}
        out['locations_index'] = o.observe_locations_index(c)
        out['locations'] = {slug: {m: o.observe_location(c, slug, when) for m, when in o.FIXED_MOMENTS.items()}
                            for slug in o.MOMENT_SLUGS}
        out['search'] = {q: o.observe_search(c, q) for q in o.QUERIES}
        out['contact'] = o.observe_contact(c)
        out['api_pages'] = o.observe_api_pages(c)
        out['api_images'] = o.observe_api_images(c)
        out['api_documents'] = o.observe_documents_api(c)
        out['data'] = o.observe_data()
        out['pages_text'] = {u: o.observe_page_text(c, u) for u in ['/', '/gallery/', '/about/', '/contact-us/']}
        out['sitemap'] = o.observe_sitemap(c)
        os.makedirs(os.path.dirname(o.EXPECTED_PATH), exist_ok=True)
        with open(o.EXPECTED_PATH, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write('\n')
