export function requiredPatches(mods) {
  const needs = new Set()
  const tweaks = mods.has('uttaf')
  const sierra = mods.has('utssierra')
  const wagon = mods.has('utswagon')
  if (tweaks && mods.has('utskangaroo')) needs.add('spare')
  if (tweaks && sierra) needs.add('trucks')
  if (wagon && !mods.has('utskangaroo')) needs.add(tweaks ? 'tweaks' : sierra ? 'sierra' : 'stock')
  if (mods.has('utskangaroo')) {
    if (wagon) needs.add('camper')
    if (mods.has('utsroadrituals')) needs.add('cat')
  }
  return needs
}

// Recognize the same top-level filenames as the Windows installer, including
// browser duplicates. No user path or unrecognized filename is sent to the Hub.
const builds = {
  uttaf: /^BaronsUnderTheTweaksAndFixes_v[0-9][0-9a-z.-]*_\d+$/i,
  utssierra: /^SIERRA98_v[\d.]+_2$/i,
  utswagon: /^Wagon_v[\d.]+_\d+$/i,
  utskangaroo: /^CamperMini_v[0-9][0-9a-z.-]*_\d+$/i,
  utsroadrituals: /^RoadRituals(?:_Standalone)?_v[0-9][0-9a-z.-]*_\d+$/i
}
const legacy = {
  utssierra: /^(?:SierraCollision_32|SierraBedboxGuard_beta15_34|SIERRA98_WorldDiscovery_v[\d.]+_4|SIERRA99_v[\d.]+_Bodywork_5|SIERRA99_FuelCap_v[\d.]+_6|BaronsUnderTheTweaksAndFixes_SIERRA_Compat_v[\w.-]+_for_v[\d.]+_3)$/i,
  utskangaroo: /^CamperMini_CollisionProfile_v[\w.-]+_\d+$/i,
  utsroadrituals: /^Energized_v[\w.-]+_\d+$/i
}
const patch = /^(?:Kangaroo0[78]\d_(?:Wagon|RoadRituals)_43|Kangaroo_UTTAF17_Spare_42|BaronCombined_v[\d.]+_\d+|Sierra_v[\d.]+_UTTAFbeta15_34|Wagon_Return_(?:Stock|Sierra104|UTTAFBeta14or15)_27|(?:Wagon|RoadRituals)_Kangaroo_v[\d.]+_\d+)$/i

export function identify(file) {
  const match = /^UnderTheSand_(.+)_P(?:\s*\(\d+\))?\.pak$/i.exec(file)
  if (!match) return null
  const key = match[1]
  if (/^BaronSpawnShortcuts_41$/i.test(key)) return {kind:'addon', id:'shortcuts'}
  if (/^BaronInstalledMods_40$/i.test(key)) return {kind:'patch', id:'menu'}
  if (patch.test(key)) return {kind:'patch'}
  for (const [id, pattern] of Object.entries(builds)) {
    if (pattern.test(key)) return {kind:'mod', id}
    if (legacy[id]?.test(key)) return {kind:'legacy', id}
  }
  return null
}

export function plan(catalog, files, selected, repairOnly = false) {
  if (repairOnly && selected.size) throw new Error('Patch repair cannot install mods.')
  const active = new Set(selected)
  const guide = active.delete('shortcuts')
  const guideOnly = guide && !active.size
  const kept = [], issues = [], writes = []
  const previous = files.filter(f => (!guideOnly && f.kind === 'patch' && (!repairOnly || f.id !== 'menu')) || selected.has(f.id))
  const desired = []
  for (const [id, mod] of Object.entries(guideOnly ? {} : catalog.mods)) {
    const found = files.filter(f => f.id === id && f.kind === 'mod')
    if (found.length) active.add(id)
    if (selected.has(id)) {
      desired.push(mod)
    } else if (found.length) {
      if (found.length !== 1 || !matches(found[0], mod)) {
        issues.push(repairOnly ? 'Repair stopped. Use the full installer to check the build of '+mod.title+'.' : 'Select '+mod.title+' to replace its older, duplicate or modified files with '+mod.version+', or move them outside Paks first.')
      } else kept.push(mod)
    }
  }
  if (guide) desired.push(catalog.shortcuts)
  if (active.size && !repairOnly) desired.push(catalog.menu)
  const patches = [...requiredPatches(active)].map(key => catalog.patches[key])
  for (const item of [...desired, ...patches]) {
    const index = previous.findIndex(f => f.file.toLowerCase() === item.file.toLowerCase())
    if (index >= 0 && matches(previous[index], item)) {
      previous.splice(index,1)
      kept.push(item)
    } else {
      writes.push(item)
    }
  }
  return {patches, kept, previous, writes, issues}
}

function matches(existing, item) {
  return existing.file.toLowerCase() === item.file.toLowerCase() && existing.digest === item.digest
}
