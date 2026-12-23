from datetime import datetime, timezone
from hashlib import sha256
from html import escape
from pathlib import Path
import json
import re
from urllib.request import urlopen
from urllib.error import HTTPError


def stamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(timezone.utc)
    return f'<time datetime="{dt.isoformat()}">{dt:%d %b %Y, %H:%M} UTC</time>'


def dates(rows, current):
    releases = sorted((r for r in rows if not r['draft'] and r['published_at']),
                      key=lambda r: r['published_at'], reverse=True)
    for i, row in enumerate(releases):
        if row['tag_name'] != current:
            continue
        result = 'Posted ' + stamp(row['published_at'])
        if i + 1 < len(releases):
            prev = releases[i+1]
            tag = escape(prev['tag_name'].removeprefix('installer-'))
            result += ' · Previous ' + tag + ' · ' + stamp(prev['published_at'])
        return '<span class="release-dates">' + result + '</span>'
    return ''


def advance(old, digest, now):
    if old.get('digest') == digest:
        return old
    return dict(digest=digest, posted=now, previous=old['posted'])


def publish_dates():
    root = Path('site')
    state = root / 'hub-history.json'
    h = sha256()
    for path in sorted(root.rglob('*')):
        if path.is_file() and path != state:
            h.update(path.relative_to(root).as_posix().encode() + bytes(1))
            h.update(sha256(path.read_bytes()).digest())
    now = datetime.now(timezone.utc).isoformat(timespec='seconds')
    try:
        with urlopen('https://21baronth.github.io/utsmods/hub-history.json?v=' + h.hexdigest(), timeout=30) as response:
            old = json.load(response)
    except HTTPError as exc:
        if exc.code != 404:
            raise
        # First successful deployment of the pre-history Hub revision 1f2f484.
        old = dict(posted='2026-12-22T18:33:18Z')
    data = advance(old, h.hexdigest(), now)
    state.write_text(json.dumps(data), encoding='utf8')
    line = ('<span class="hub-history">Hub updated ' + stamp(data['posted']) +
            ' · Previous version ' + stamp(data['previous']) + '</span>')
    for page in root.glob('*.html'):
        html = page.read_text(encoding='utf8')
        if '<footer>' in html:
            page.write_text(html.replace('<footer>', '<footer>'+line, 1), encoding='utf8')


if __name__ == '__main__':
    publish_dates()
