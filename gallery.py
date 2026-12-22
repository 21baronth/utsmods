from html import escape
from pathlib import Path

tools = {
    'utspoicreator': [
        ('poi-0241-categories', 'In Props, open Furniture & interiors, then Shelves, cabinets & lockers. Each folder shows how many assets match the current filters.'),
        ('poi-024-design', 'Preview five workshop props in Garage 01. Orange marks the estimated doorway clearance.'),
        ('poi-024-motel', 'Compare the rooms and balcony on the upper floor of Sundown Motor Lodge.'),
        ('poi-024-upstairs', 'Edit the upstairs furniture in 3D with the wall cut set to 1.15 m.'),
        ('poi-024-room2', 'The upstairs motel room in UNDER the SAND after exporting the project.'),
        ('poi-024-shelf', 'Place a box on a shelf by choosing a supported height.'),
        ('poi-024-sync', 'Review the linked café copies before applying a change to the entire row.'),
        ('poi-022-dust', 'Dusthaven Service Station has 67 placements. The workshop faces the rest stop across the road.'),
        ('poi-022-perimeter', 'Trace the lot and leave a 6 m opening for a driveway. The preview fits 74 fence panels around the site.'),
        ('poi-022-support', 'Choose the tabletop from four surface heights and check the crate in 3D before placing it.'),
        ('poi-022-walk', 'The Workshop gate walking start in UNDER the SAND. Press F6 on Windows to check the approach to the garage.'),
        ('poi-020-motor', 'Motor court groups a furnished garage and two service bays. Rotate the preview to inspect all 18 objects.'),
        ('poi-020-site', 'Use the site plan to position a set before placing it. The gold pivot marks its starting point.'),
        ('poi-020-test', 'Courtyard Stop in UNDER the SAND during an F6 test. The finished project combines the garage, café and loading yard.'),
        ('poi-018-grading', 'This 25 m road rises 2.40 m for a 9.6% grade. Review the estimated cut and fill before reshaping the sand.'),
        ('poi-018-slopes', 'The slope map shows where the ramp meets the level pad. Orange marks slopes of at least 15% and red starts at 30%.'),
        ('poi-018-bend', 'Hillside Bend in UNDER the SAND. The F6 flying camera shows how the sloped approaches meet the level curve.')],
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
        ('wagon-outback', 'The Outback with its doors removed, parked beside the Huntress in the garage yard.'),
        ('outback-liftgate', 'Outback 1.0 with its rear liftgate raised.'),
        ('huntress-tailgate', 'Huntress 1.0 with the side-hinged tailgate open and Outback on the left.')],
    'uttaf': [
        ('garage', 'The home garage with the steering wheel display on the back wall.'),
        ('storage', 'Shelves for spare parts and the tire racks beside the display.'),
        ('parking', 'The extended parking area outside the garage.')],
    'utskangaroo': [
        ('kangaroo-081-garage', 'Camp set up beside the home garage, with the bridge in the background.'),
        ('kangaroo-081-chairs', 'Both folding chairs under the awning at home.'),
        ('kangaroo-081-stabilizers', 'The stabilizers and folding chairs viewed from the rear of the camper.'),
        ('kangaroo-081-tapes', 'Round metal selectors flank the 14 cassette slots.'),
        ('kangaroo-080-mesa', 'Mesa Sunset above Queen of Sand. The three switches control cabin colors, outdoor fabric and reset.'),
        ('kangaroo-080-paint', 'Red exterior paint covers the camper and its door.'),
        ('kangaroo-080-sage', 'Sand and sage upholstery with matching walls.'),
        ('kangaroo-080-terracotta', 'Terracotta and cream in the sleeping area and dinette.'),
        ('kangaroo-080-charcoal', 'Charcoal and tan with coordinated cushions and bedding.')],
    'utsroadrituals': [
        ('ritual-compact', 'Compact HUD with four buffs. The red 1 marks the final tunnel for Thirst.'),
        ('ritual-full', 'All 22 effects at 1080p. Eight expire on the next crossing.'),
        ('ritual-next', 'The Mastery checklist shows the next step for Ready for the Road.'),
        ('buffs', 'The Vehicle tab shows the oil level needed for Well Lubricated.'),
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
    note='<p>The first four images show v0.8.1 at the home garage. The remaining images show v0.8.0 customization on the test map.</p>' if repo=='utskangaroo' else ''
    if repo=='utswagon':
        note='<p>The first three photos show v0.3.10. The last two show the rear doors in v1.0.0.</p>'
    heading='Editor and in-game screenshots' if repo=='utspoicreator' else 'Editor screenshots' if repo in tools else 'In-game screenshots'
    return f"""<section class="gallery" aria-label="{heading}">
    <h2>{heading}</h2>{note}<div class="frames">{''.join(frames)}</div>
    <dialog class="viewer" aria-label="Screenshot viewer"><div class="bar">
    <a target="_blank" rel="noopener">Full size ↗</a>
    <button class="prev" aria-label="Previous screenshot">←</button>
    <button class="next" aria-label="Next screenshot">→</button>
    <button class="close" autofocus aria-label="Close viewer">×</button></div>
    <img alt=""><p aria-live="polite"></p></dialog></section>"""
