const finder = document.querySelector('#patch-finder')
const options = finder.querySelector('details')
const results = finder.querySelector('#matches')

function selectPatches() {
  const mods = new Set(Array.from(finder.querySelectorAll(':checked'), item => item.value))
  const needs = new Set()
  const tweaks = mods.has('uttaf')
  const sierra = mods.has('utssierra')
  const wagon = mods.has('utswagon')
  if (tweaks && sierra) needs.add('trucks')
  if (wagon) needs.add(tweaks ? 'tweaks' : sierra ? 'sierra' : 'stock')
  if (mods.size === 5) {
    needs.add('combined')
  } else if (mods.has('utskangaroo')) {
    if (wagon) needs.add('camper')
    if (mods.has('utsroadrituals')) needs.add('cat')
  }
  for (const row of results.children) row.hidden = !needs.has(row.dataset.patch)
  results.hidden = !needs.size
  finder.querySelector('output').textContent = !mods.size
    ? 'Select your mods to see the required files.'
    : !needs.size ? 'No additional patches required for this selection.'
    : needs.size === 1 ? '1 required patch' : needs.size + ' required patches'
}
function openFinder() {
  if (location.hash === '#patch-finder') options.open = true
}
window.addEventListener('hashchange', openFinder)
window.addEventListener('pageshow', selectPatches)
finder.addEventListener('change', selectPatches)
openFinder()
selectPatches()
