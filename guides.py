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
'Build roadside stops with stock buildings and props, sculpt desert terrain and save editable layouts.',
'Combine multiple locations in one playable PAK. Custom slots start at PLACE_23, keeping the stock locations in the generator.'], [
'Open the browser editor and select the stock PAK. Select the entire Paks folder if you want the editor to check for other controller overrides.',
'Start a 45 × 60 metre plane. Arrange stock meshes, save your project and choose Export Playable PAK.',
'Close the game, place the exported PAK beside the stock PAK and start a new world to roll a fresh location list.'],
'Keep the project order consistent when re-exporting for an existing save. Save layouts with moved interactive actors or larger planes as editable projects.'),
'utscollisionworkshop': ('collision-workshop', [
'Compare a vehicle’s visible body with the shapes that determine where it hits other objects.',
'Move, rotate and resize shapes in 3D. Merge boxes to reduce the number of parts, then check that doorways and gaps remain open.',
'Export a separate patch so you can revert by removing it.'], [
'Open the browser editor with WebGL 2 enabled and try the practice pickup to learn the controls.',
'Choose Open PAK and select a real vehicle mod, the stock PAK or your Paks folder. Pick a vehicle and adjust its shapes.',
'Save the editable project before exporting a patch. Test clearance in the game with the patch installed.'],
'The practice pickup is for previews only. New convex hulls require the Windows editor, Python with Tk and the game’s PhysX libraries. The Windows ZIP contains source code.')
}
