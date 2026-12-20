from html import escape
from pathlib import Path

tools = {
    'utspoicreator': [
        ('poi-017-finder', 'The gold route leads from the saved position to Roadside Diner. Select a numbered road to preview a different destination.'),
        ('poi-017-checkpoint', 'The checkpoint puts Roadside Diner on road #18 and adds two loot items. Launch test and Create playtest ZIP use this same checkpoint.'),
        ('poi-017-survival', 'In-game survival test on road #18. The player starts on foot facing Roadside Diner, about 99 m away.')],
    'utsvehicleworkshop': [
        ('vehicle-parts', 'A two-tone Sierra project with the body selected in the Parts tab.'),
        ('vehicle-materials', 'Material Manager highlights the hood for a new finish.'),
        ('vehicle-engine', 'The engine bay editor shows component placement from above.')],
    'utscollisionworkshop': [
        ('collision-practice', 'The practice pickup with its cab collision box selected.'),
        ('collision-side', 'A side view of the Bear shows how the collision shapes line up.'),
        ('collision-sierra', 'The Sierra ’98 body with collision tools open and a box selected.')],
}

photos = {
    **tools,
    'utswagon': [
        ('wagon-huntress', 'The Huntress outside the garage, with its square headlights and long roofline.'),
        ('wagon-badge', 'The Huntress dashboard with raised ivory lettering above the glove compartment.'),
        ('wagon-outback', 'The Outback with its doors removed, parked beside the Huntress in the garage yard.')],
    'uttaf': [
        ('garage', 'The home garage with the steering wheel display on the back wall.'),
        ('storage', 'Shelves for spare parts and the tire racks beside the display.'),
        ('parking', 'The extended parking area outside the garage.')],
    'utskangaroo': [
        ('kangaroo-050-steps', 'The entry door is open and the folding steps are down.'),
        ('kangaroo-050-cabin', 'The sleeping area, bedside lamp and dining table viewed from the front of the cabin.'),
        ('kangaroo-050-kitchen', 'The kitchenette with its microwave and window blinds.')],
    'utsroadrituals': [
        ('buffs', 'The Vehicle tab shows the oil level needed for Well Lubricated.'),
        ('mastery', 'The Mastery tab tracks groups of preparation tasks.'),
        ('perks', 'Sweet Rewards with all 21 anniversary cakes collected.')],
    'utssierra': [
        ('twins', 'The extended-cab ’99 and the ’98 parked together outside the garage.'),
        ('pickup', 'Bed rails, an exterior fuel can and a tailgate-mounted shovel.'),
        ('front', 'The Sierra ’98 with a grille guard and roof lights.')],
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
    note='<p>Captured in Kangaroo v0.5.0 Public Beta.</p>' if repo=='utskangaroo' else ''
    if repo=='utswagon':
        note='<p>Captured in Wagon v0.3.10 with the Stock return-home file.</p>'
    heading='Editor and in-game screenshots' if repo=='utspoicreator' else 'Editor screenshots' if repo in tools else 'In-game screenshots'
    return f"""<section class="gallery" aria-label="{heading}">
    <h2>{heading}</h2>{note}<div class="frames">{''.join(frames)}</div>
    <dialog class="viewer" aria-label="Screenshot viewer"><div class="bar">
    <a target="_blank" rel="noopener">Full size ↗</a>
    <button class="prev" aria-label="Previous screenshot">←</button>
    <button class="next" aria-label="Next screenshot">→</button>
    <button class="close" autofocus aria-label="Close viewer">×</button></div>
    <img alt=""><p aria-live="polite"></p></dialog></section>"""
