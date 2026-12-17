# Slug, feature highlights, setup steps and compatibility notes.
guides = {
'uttaf': ('tweaks-and-fixes', [
'Remap keys under Settings → Keyboard. You can also start the engine by pressing your reverse key.',
'On supported dashboards, blinking warning lights indicate a value below 20%. A steady light means the value reached zero or the part is missing.',
'Check battery charge on a 0–14 scale and use the Tire Patching Kit on the tire or rim.'], [
'Close the game and back up your saves. Choose one edition.',
'For 2.0 Beta 15, extract the ZIP and replace the previous UTTAF PAK in your game’s Paks folder. Keep your vehicle packages.',
'For the older configurable v1.23.1 build, extract its installer and run Install.cmd with Python 3.9 or newer.'],
'The features above describe Beta 15. If you use SIERRA, rerun its installer after changing UTTAF so it can check the installed version.'),
'utskangaroo': ('kangaroo', [
'Open the door, blinds and curtains with the interact key. Rest in the bed while parked.',
'Hold cargo near a compatible mount to see a green preview. Assemble spare tires on their rims before hanging them.',
'Return home while hitched to park behind the garage. Mounted cargo stays attached. Loose items from the cabin and rear platform move to the blue container.'], [
'Choose the PAK or extract the ZIP. Both contain the same camper.',
'Close the game, back up your save and move older CamperMini and CamperMini_CollisionProfile PAKs out of the Paks folder. Copy in the new PAK without renaming it.',
'Stand on foot with 10 metres of clear, level ground ahead and press Ctrl+Y once. The hitch should appear about 7 metres away.'],
'The public beta runs with the base game. Leave space between campers when saving so the game can match cargo to the correct sockets.'),
'utssierra': ('sierra', [
'Choose the angular ’98 or the extended-cab ’99. Both trucks can share one save.',
'Open the cross-bed toolbox, load the bed and fit accessories to the roof, guard and exterior mounts.',
'Both trucks use the VRUM550M engine and accept the stock trailer coupling. Each cab has a working radio and six cassette slots.'], [
'Close the game and back up your saves. Download the Windows ZIP and extract the entire folder.',
'Run Install.cmd. If prompted, select the UNDER the SAND installation folder. The packaged installer includes the built PAKs and runs without Python.',
'Run the installer again after changing UTTAF. It detects the matching Beta 15 build and applies the included patch automatically.'],
'Leave beta15.pak inside the installer folder. UTTAF controls roadside discovery and home parking when those features are enabled.'),
'utsroadrituals': ('road-rituals', [
'Earn 22 temporary buffs by preparing for a trip. Try feeding your cat, checking tire pressure and packing a spare wheel.',
'Complete groups of tasks to unlock mastery bonuses. The handbook lists each requirement, effect and duration.',
'Collect unique anniversary cakes for seven permanent perks. Your existing discoveries count, and duplicates give no extra credit.'], [
'Close the game and remove older Road Rituals or Energized PAKs.',
'Copy the standalone PAK into the Paks folder, keeping its filename intact.',
'Press B in the garage and browse with the arrow keys or J and K. Park before opening the handbook on the road because time keeps moving.'],
'No loader or other mod is required. Version 0.9.1 was tested on Steam build 24481784 with UTTAF Beta 15 and SIERRA 1.1.0.'),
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
