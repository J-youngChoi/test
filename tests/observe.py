"""유저가 보는 결과(글자 · 순서 · 링크 · 응답 코드)를 뽑는 관찰 함수.

기대값(tests/expected/legacy_2022.json)은 2022년 원본(태그 legacy-start · .venv)이 이 함수로
실제로 낸 출력이다. 같은 함수를 새 판에서 돌려 견준다. HTML의 세부(클래스 · 태그 구조)는 보지 않는다.
"""
import json
import os
import re
from contextlib import contextmanager
from datetime import datetime
from unittest import mock

from bs4 import BeautifulSoup
from django.core.management import call_command
from django.test import TestCase

EXPECTED_PATH = os.path.join(os.path.dirname(__file__), 'expected', 'legacy_2022.json')

# 원본의 영업 상태 판정은 datetime.now()(시간대 없음)를 쓴다 — 시각을 고정해 본다.
# 2019-02-11은 월요일, 2019-02-12 화, 2019-02-16 토, 2019-02-17 일.
FIXED_MOMENTS = {
    'mon_noon': datetime(2019, 2, 11, 12, 0),
    'mon_night': datetime(2019, 2, 11, 23, 0),
    'tue_noon': datetime(2019, 2, 12, 12, 0),
    'sat_noon': datetime(2019, 2, 16, 12, 0),
    'sun_noon': datetime(2019, 2, 17, 12, 0),
}


def _wagtail_models(*names):
    """Wagtail 2.x(wagtail.core.models)와 새 판(wagtail.models) 어느 쪽에서도 돈다."""
    try:
        import wagtail.models as m
    except ImportError:
        import wagtail.core.models as m
    return tuple(getattr(m, n) for n in names)


def load_expected():
    with open(EXPECTED_PATH, encoding='utf-8') as f:
        return json.load(f)


def soup_of(response):
    return BeautifulSoup(response.content.decode('utf-8'), 'html.parser')


def visible_text(soup):
    """머리(헤더) · 바닥(푸터) · 스크립트를 뺀 화면 글자."""
    soup = BeautifulSoup(str(soup), 'html.parser')
    for tag in soup.select('script, style, noscript, .header, footer, head'):
        tag.decompose()
    return re.sub(r'\s+', ' ', soup.get_text(' ', strip=True)).strip()


def hrefs(soup, prefix):
    return [a['href'] for a in soup.find_all('a', href=True) if a['href'].startswith(prefix)]


class BakeryTestCase(TestCase):
    """원본 서버와 같은 예제 데이터(base/fixtures/bakerydemo.json)를 테스트 DB에 넣는다."""

    @classmethod
    def setUpTestData(cls):
        Page, Site = _wagtail_models('Page', 'Site')
        # load_initial_data와 같은 순서: 셋업이 만든 기본 사이트 · 페이지를 지우고 예제 데이터를 넣는다.
        # (미디어 복사는 하지 않는다 — 이미 media/에 있다.)
        if Site.objects.filter(hostname='localhost').exists():
            Site.objects.get(hostname='localhost').delete()
        if Page.objects.filter(title='Welcome to your new Wagtail site!').exists():
            Page.objects.get(title='Welcome to your new Wagtail site!').delete()
        call_command('loaddata', os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 'bakerydemo', 'base', 'fixtures', 'bakerydemo.json'),
            verbosity=0)
        call_command('update_index', verbosity=0)

    expected = load_expected() if os.path.exists(EXPECTED_PATH) else {}


@contextmanager
def frozen_now(moment):
    """locations.models가 쓰는 datetime.now()를 고정한다."""
    class FixedDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return moment
    with mock.patch('bakerydemo.locations.models.datetime', FixedDatetime):
        yield


# ---- 관찰 함수 ------------------------------------------------------------

def observe_menu(client):
    r = client.get('/')
    s = soup_of(r)
    logo = s.select_one('a.logo')
    nav = s.select_one('#main-navigation')
    toggle = s.find('button', attrs={'aria-label': 'Mobile menu'})
    return {
        'status': r.status_code,
        'title': re.sub(r'\s+', ' ', s.title.get_text(' ', strip=True)) if s.title else None,
        'h1': [h.get_text(' ', strip=True) for h in s.find_all('h1')],
        'logo': [logo.get_text(strip=True), logo['href']] if logo else None,
        'menu': [[a.get_text(' ', strip=True), a['href']] for a in nav.select('ul.nav > li > a')] if nav else None,
        'toggle': {
            'present': toggle is not None,
            'target': (toggle.get('data-target') or toggle.get('data-bs-target')) if toggle else None,
        },
    }


def observe_menu_status(client, links):
    return {href: client.get(href).status_code for href in links}


def observe_blog_index(client):
    r = client.get('/blog/')
    s = soup_of(r)
    posts = [h for h in hrefs(s, '/blog/') if not h.startswith('/blog/tags/')]
    tags = [[a.get_text(' ', strip=True), a['href']] for a in s.find_all('a', href=True)
            if a['href'].startswith('/blog/tags/')]
    return {'status': r.status_code, 'posts': posts, 'tags': tags}


def observe_blog_tag(client, slug):
    r = client.get('/blog/tags/%s/' % slug)
    if r.status_code in (301, 302):
        return {'status': r.status_code, 'location': r['Location']}
    s = soup_of(r)
    return {'status': r.status_code,
            'posts': [h for h in hrefs(s, '/blog/') if not h.startswith('/blog/tags/')]}


def observe_bread(client, slug):
    r = client.get('/breads/%s/' % slug)
    s = soup_of(r)
    meta = {}
    for li in s.select('ul.bread-meta > li'):
        h = li.find('h4')
        if h:
            p = li.find('p')
            meta[h.get_text(strip=True)] = p.get_text(' ', strip=True) if p else [
                x.get_text(' ', strip=True) for x in li.select('ul li')]
    return {'status': r.status_code, 'h1': s.find('h1').get_text(strip=True), 'meta': meta}


def observe_breads_index(client):
    r = client.get('/breads/')
    s = soup_of(r)
    return {'status': r.status_code,
            'links': [h for h in hrefs(s, '/breads/') if h != '/breads/'],
            'page2_status': client.get('/breads/?page=2').status_code,
            'page999_status': client.get('/breads/?page=999').status_code}


def observe_location(client, slug, moment):
    with frozen_now(moment):
        r = client.get('/locations/%s/' % slug)
    s = soup_of(r)
    hours = [re.sub(r'\s+', ' ', t.get_text(' ', strip=True)) for t in s.select('time.location-time')]
    stand = s.select_one('p.stand-first')
    return {'status': r.status_code,
            'status_text': re.sub(r'\s+', ' ', stand.get_text(' ', strip=True)) if stand else None,
            'hours': hours}


def observe_locations_index(client):
    r = client.get('/locations/')
    return {'status': r.status_code, 'links': [h for h in hrefs(soup_of(r), '/locations/') if h != '/locations/']}


def observe_search(client, q):
    r = client.get('/search/', {'q': q})
    s = soup_of(r)
    items = []
    for li in s.select('.col-md-8 ul > li'):
        a = li.find('a', href=True)
        if a:
            label = li.find('h4').get_text(' ', strip=True)
            items.append([label, a['href']])
    return {'status': r.status_code,
            'items': sorted(items),
            'no_results': 'No results found' in s.get_text()}


CONTACT_POST = {'subject': 'Hello bakery', 'your_name': 'Kim Baker', 'your_email': 'kim@example.com',
                'purpose': 'Feedback', 'body': 'Love the bread.'}


def observe_contact(client):
    from wagtail.contrib.forms.models import FormSubmission
    g = client.get('/contact-us/')
    s = soup_of(g)
    fields = [e.get('name') for e in s.select('form input, form textarea, form select')
              if e.get('name') and e.get('name') != 'csrfmiddlewaretoken']
    purposes = [o.get('value') for o in s.select('select[name=purpose] option')]
    before = FormSubmission.objects.count()
    p = client.post('/contact-us/', CONTACT_POST)
    after = FormSubmission.objects.count()
    raw = FormSubmission.objects.order_by('-id').first().form_data
    stored = json.loads(raw) if isinstance(raw, str) else raw  # 새 Wagtail은 JSONField라 dict로 돌려준다
    return {'get_status': g.status_code, 'fields': fields, 'purposes': purposes,
            'post_status': p.status_code, 'thanks': 'Thanks! We\'ve received your message and will get back to you shortly.' in soup_of(p).get_text(' ', strip=True),
            'saved_count_delta': after - before, 'stored': stored}


def observe_api_pages(client):
    r = client.get('/api/v2/pages/')
    return {'status': r.status_code, 'json': r.json()}


def observe_api_images(client):
    r = client.get('/api/v2/images/')
    j = r.json()
    return {'status': r.status_code, 'total_count': j['meta']['total_count'],
            'items': [[i['id'], i['title'], i['meta']['type']] for i in j['items']],
            'keys': sorted(j['items'][0].keys())}


def observe_data():
    from wagtail.images.models import Image
    Page, = _wagtail_models('Page')
    return {'pages': Page.objects.count(), 'images': Image.objects.count(),
            'page_slugs': sorted(Page.objects.values_list('slug', flat=True)),
            'image_titles': sorted(Image.objects.values_list('title', flat=True))}


def observe_page_text(client, url):
    r = client.get(url)
    s = soup_of(r)
    return {'status': r.status_code, 'h1': [h.get_text(' ', strip=True) for h in s.find_all('h1')],
            'text': visible_text(s)}


def observe_sitemap(client):
    r = client.get('/sitemap.xml')
    locs = sorted(re.sub(r'^https?://[^/]+', '', m) for m in re.findall(r'<loc>([^<]+)</loc>', r.content.decode()))
    return {'status': r.status_code, 'locs': locs}


def observe_documents_api(client):
    r = client.get('/api/v2/documents/')
    return {'status': r.status_code, 'total_count': r.json()['meta']['total_count']}


QUERIES = ['bread', 'london', 'yeast', 'zzzz', 'Iceland']
MOMENT_SLUGS = ['wellington', 'london', 'new-york', 'reykjavik', 'hofn', 'akranes']
TAG_SLUGS = ['baking', 'dessert', 'fermentation', 'fire', 'grain', 'sandwich', 'soda', 'yeast', 'nope']
