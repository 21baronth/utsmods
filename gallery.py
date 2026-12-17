from html import escape
from pathlib import Path

photos = {
    'uttaf': [
        ('garage', 'The home garage with the steering wheel display on the back wall.'),
        ('storage', 'Shelves for spare parts and the tire racks beside the display.'),
        ('parking', 'The extended parking area outside the garage.')],
    'utskangaroo': [
        ('stairs', 'The entry steps fold out beneath the open door.'),
        ('cabin', 'The table and bed sit on opposite sides of the aisle.'),
        ('cargo', 'A full cassette rack between the two windows.')],
    'utsroadrituals': [
        ('buffs', 'The Vehicle tab shows the oil level needed for Well Lubricated.'),
        ('mastery', 'The Mastery tab tracks groups of preparation tasks.'),
        ('perks', 'Sweet Rewards with all 21 anniversary cakes collected.')],
    'utssierra': [
        ('twins', 'The extended-cab ’99 and the ’98 parked together outside the garage.'),
        ('pickup', 'Bed rails, an exterior fuel can and a tailgate-mounted shovel.'),
        ('front', 'The SIERRA ’98 with a grille guard and roof lights.')],
}

def gallery(repo):
    if repo not in photos:
        return ''
    frames=[]
    for slug,caption in photos[repo]:
        url=f'screenshots/{slug}.png'
        if not (Path('site')/url).is_file():
            raise FileNotFoundError(url)
        caption=escape(caption)
        frames.append(f'<figure><a href="{url}" aria-label="Enlarge image. {caption}"><img src="{url}" alt="{caption}" decoding="async"></a><figcaption>{caption}</figcaption></figure>')
    note='<p>Earlier builds shown (v0.4.18 and v0.4.21).</p>' if repo=='utskangaroo' else ''
    return f"""<section class="gallery" aria-label="In-game screenshots">
    <h2>In-game screenshots</h2>{note}<div class="frames">{''.join(frames)}</div>
    <dialog class="viewer" aria-label="Screenshot viewer"><div class="bar">
    <a target="_blank" rel="noopener">Full size ↗</a>
    <button class="prev" aria-label="Previous screenshot">←</button>
    <button class="next" aria-label="Next screenshot">→</button>
    <button class="close" autofocus aria-label="Close viewer">×</button></div>
    <img alt=""><p aria-live="polite"></p></dialog></section>"""
