# Slug, feature highlights, setup steps and compatibility notes.
guides = {
'uttaf': ('tweaks-and-fixes', [
'Dragged items collide with vehicles. Release stuck items with the Drop key. Returning home resets your trip’s tunnel count and preserves your best record.',
'Remap keys under Settings → Keyboard. Choose an engine for fuel economy or hauling, fit tires for the terrain and tow with more stable trailer suspension.',
'Check battery charge on a 0–14 scale and patch worn tires on the road. On supported dashboards, warning lights blink below 20% and stay on at zero or when a part is missing.',
'Store up to 45 tires and 14 steering wheels in your garage. When space allows, the vehicle you drive home gets the indoor bay.',
'Find Sierra pickups and Wagon vehicles at roadside spawn points when their mods are installed. UTTAF skips occupied spots and vehicles you have already discovered.'], [],
'UTTAF works on its own and is the recommended base for this collection. The other four mods can also run without it. Use Beta 15.2 for Update 36. When upgrading manually, remove the beta 15.1 main PAK and any standalone beta 15.1 GrabFix PAK. Keep standalone Trailer Carryover separate.'),
'utskangaroo': ('kangaroo', [
'Open the door, blinds and curtains with the interact key. Rest in the bed while parked.',
'Hold cargo near a compatible mount to see a green preview. Assemble spare tires on their rims before hanging them.',
'Return home while hitched to park behind the garage. Mounted cargo stays attached. Loose items from the cabin and rear platform move to the blue container.'], [],
'The public beta runs with the base game. Leave space between campers when saving so the game can match cargo to the correct sockets.'),
'utssierra': ('sierra', [
'Choose the angular ’98 or the extended-cab ’99. Both trucks can share one save.',
'Open the cross-bed toolbox, load the bed and fit accessories to the roof, guard and exterior mounts.',
'Both trucks use the VRUM550M engine and accept the stock trailer coupling. Each cab has a working radio and six cassette slots.'], [],
'UTTAF controls roadside discovery and home parking when those features are enabled.'),
'utsroadrituals': ('road-rituals', [
'Earn 22 temporary buffs by preparing for a trip. Try feeding your cat, checking tire pressure and packing a spare wheel.',
'Complete groups of tasks to unlock mastery bonuses. The handbook lists each requirement, effect and duration.',
'Save in the garage to keep every READY buff. Save on the road to resume with the same active buffs and tunnels remaining. Reloading costs no tunnels.',
'Returning home or dying clears trip buffs. Loading a save restores the state you saved, including which buffs had already expired.',
'Collect unique anniversary cakes for seven permanent perks. Your existing discoveries count, and duplicates give no extra credit.'], [],
'Road Rituals works on its own. Upgrading to v0.9.3 keeps your cake collection. Older saves lack temporary buff data, so earn those buffs again and save. Keep a backup before removing the mod.'),
'utswagon': ('wagon', [
    'Huntress and Outback are separate vehicles. Both use the steering wheel you are holding to show where it fits.',
    'The Huntress rear cargo basket and roof rails have fitted collision shapes. The tailgate has a dedicated shovel mount.',
    'Look for raised ivory lettering with a dark border on the Huntress dashboard. The wider tailgate badge reverses those colors.',
    'Three return-home patches cover different game setups. Choose one so the game can select the vehicle for the trip home.'], [],
    'Use exactly one Wagon return file. Other mods that replace CONT_Level can interfere with returning home.'),
'utsvehicleworkshop': ('vehicle-workshop', [
'Turn a model into a driveable vehicle with working panels, its own ID and a spawn shortcut.',
'Use Material Manager to assign a finish to a whole object or to individual faces. Face assignments take priority.',
'Inspect the engine bay and check for clipping before exporting a standalone PAK.'], [
'Open the web editor or extract the Windows ZIP and run Launch.cmd with Python and Tk installed. Select the stock game PAK.',
'Import the model and textures together. Fit the panels and components, save the project and export the vehicle.',
'Close the game and copy the exported PAK into the Paks folder. On a test save, stand in an open area and press Ctrl+F7 or your chosen shortcut.'],
'The web editor saves .vwproject files and the Windows version uses .utsvehicle files. Keep your original model and textures alongside the Windows project.'),
'utspoicreator': ('poi-creator', [
'New in v0.15.0 · The spawner inspector checks loot, cars, trailers, vending machines and buried secrets. Find nearby conflicts with clearance rings and locate secrets above or below the sand.',
'Compare rules for a new world, a save copy or F6 Survival. Change World loop to see vehicle unlocks or More Items to compare estimated loot rolls. The preview leaves your project and saves untouched.',
'Organize assets into collections, revisit recent placements and filter by group, size or export type. Hover over a model to preview its dimensions.',
'Switch to Blueprint for a plan of the lot. Use the orientation cube or view menu to check heights from the front, back or either side.',
'Open Inspect to see map bounds, alignment guides, estimated overlaps and spawner icons. Check actual collisions in game.',
'Architect is the default workspace. Choose Workshop Dark or Architect Light, resize panels or collapse either side for more room.',
'Press Ctrl+K to find a command. Shift+Space focuses the viewport. Press it again or use Esc to restore the panels.',
'Classic, Studio, Canvas and Survey are still available. Upgrading from Classic opens Architect once. Select Classic again to keep it or follow the illustrated guide.',
'Sculpt desert terrain, edit any of the 22 stock POIs or extract a 45 × 60 m area from a larger flat layout. Add roads, buildings and spawn points.',
'On Windows, press F6 to inspect your unsaved POI with a flying camera or test it in survival on a temporary copy of your save.',
'Export several named locations in one PAK. Find a POI in a save, choose its road or create a playtest ZIP that starts you on foot nearby.',
'F6 Survival, playtest ZIPs and edited save copies add loot from named Creator PAKs. They also populate clear buried secret markers on the flat base and all 22 stock templates while preserving partial digging progress.',
'Edited saves and playtest ZIPs can add one undiscovered car and one trailer across the world. Trailers unlock at world loop 3. Existing vehicles stay in place.',
'Each clear vending marker gets a machine with three units in the copied save. Existing machines keep their stock. The editor reports what it added and why it skipped vehicle placements.'], [
'Choose Open editor and select your stock PAK or Paks folder. For in-game testing, extract the Windows ZIP and choose Project → Open project to load Roadside Diner from the examples folder.',
'Drag a card into Perspective, Top or Blueprint to place one copy. Click a card for repeated placement. Use the star for favorites or + to start a collection.',
'Open Scene → Spawn report and choose Needs review. Click a row to focus the marker. In Architect, turn on Inspect → Spawners to select markers directly on the map.',
'Filter the report to Loot and choose Select editable to change several items or their Always Spawn settings together. Ctrl+Z undoes the batch.',
'Press M and click two points to measure distance and height change. Esc clears the ruler. In an elevation view, drag the center handle to change height while keeping depth fixed.',
'Choose Build, Roads, Terrain, View or Inspect above the map. Open Project to generate a layout, recover edits or find POIs in a save. Validate is beside the status line.',
'In the Windows editor, press F6. Choose Flying camera to inspect the scene or Survival to pick a world saved on foot and a road. Survival can preview vehicles before they unlock. Choose a world without a trailer to test a trailer marker. Close the test with Alt+F4.',
'Place a Buried secret spawner at the sand surface, away from vehicles, vending machines and other secrets. Leave room to dig.',
'Choose Export Playable PAK and run Check export. If a previous export skipped buried secret markers, export the PAK again with v0.12.3 or later. With the game closed, copy the PAK into the game folder below.',
'Start a new world for random placement, or use Find POIs in a Save to assign a road in a separate save copy. In a new world, the game chooses vehicle markers across the map and rolls vending machines and buried secrets by chance.',
'To refresh an empty POI, open the save and matching PAK in Find POIs in a Save. Select the POI, keep its current road and click Assign to selected slot. Save the edited copy. Close the game and back up the original before replacing it.'],
'Requires a purchased copy of UNDER the SAND. Refreshing a POI can restore fully excavated secrets and collected or moved loot. Keep your original save. F6 tests exclude other mods and discard progress. Keep project names and slot IDs stable. Sculpted terrain export is experimental.'),
'utscollisionworkshop': ('collision-workshop', [
'Compare a vehicle’s visible body with the shapes that determine where it hits other objects.',
'Move, rotate and resize shapes in 3D. Merge boxes to reduce the number of parts, then check that doorways and gaps remain open.',
'Export a separate patch so you can revert by removing it.'], [
'Open the browser editor with WebGL 2 enabled and try the practice pickup to learn the controls.',
'Choose Open PAK and select a real vehicle mod, the stock PAK or your Paks folder. Pick a vehicle and adjust its shapes.',
'Save the editable project before exporting a patch. Test clearance in the game with the patch installed.'],
'The practice pickup is for previews only. New convex hulls require the Windows editor, Python with Tk and the game’s PhysX libraries. The Windows ZIP contains source code.')
}
