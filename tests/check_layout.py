"""Check generated pages, links and panels after building the Hub."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.counts = []
        self.downloads = []
        self.classes = []
        self.feed(path.read_text(encoding='utf8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if 'data-count' in data:
            self.counts.append(data['data-count'])
        if 'data-download' in data:
            assert tag == 'a' and data['href'].endswith(('.zip', '.pak'))
            self.downloads.append(data['data-download'])
        if 'id' in data:
            assert data['id'] not in self.ids, data['id']
            self.ids.add(data['id'])
        self.classes.extend(data.get('class','').split())
        for attr in ('src','href'):
            if data.get(attr):
                self.links.append(data[attr])


def check():
    root = Path('site')
    pages = {p.name: Page(p) for p in root.glob('*.html')}
    home = pages['index.html']
    assert 'road' in home.classes
    for asset in ('hub.css', 'sky.js'):
        assert any(link.startswith(asset + '?v=') for link in home.links), asset
    assert {link for link in home.links if link.startswith('cards/')} == {
        f'cards/{repo}.png' for repo in ('uttaf','utsroadrituals','utskangaroo','utssierra','utswagon',
                                          'utsvehicleworkshop','utspoicreator','utscollisionworkshop')
    }
    assert {'stars','orb','craters'} <= home.ids
    assert home.classes.count('project') == 5 and home.classes.count('tool') == 3
    assert {'web-install','installer','patch-finder','hub-versions','tools','mods'} <= home.ids
    assert len(set(home.counts)) == 8 and len(home.downloads) == 10
    count = 0
    for name, page in pages.items():
        if 'project-tabs' in page.classes:
            assert len(page.counts) == 1 and page.counts[0] in home.counts
            assert set(page.downloads) == set(page.counts)
            count += 1
            assert {'summary-panel','downloads-panel','setup-panel','versions','manual','search'} <= page.ids
            assert 'frames' in page.classes and 'viewer' in page.classes
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = unquote(url.path) or name
            if target == './':
                target = 'index.html'
            assert (root / target).is_file(), (name, link)
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids, (name, link)
    assert count == 8, count
    print('Eight project pages, download targets, local resources and fragment links verified')


if __name__ == '__main__':
    check()
