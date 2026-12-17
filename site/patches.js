import { requiredPatches } from './mod-plan.js'

const finder = document.querySelector('#patch-finder')
const options = finder.querySelector('details')
const results = finder.querySelector('#matches')

function selectPatches() {
  const mods = new Set(Array.from(finder.querySelectorAll(':checked'), item => item.value))
  const needs = requiredPatches(mods)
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
