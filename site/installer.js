import { identify, plan } from './mod-plan.js'
import { locate, scan, install } from './game-files.js'

const el = id => document.getElementById(id)
const catalog = JSON.parse(el('mod-catalog').textContent)
const pick = el('choose-folder'), choices = el('mod-choices'), status = el('install-status')
const guide = el('spawn-shortcuts')
const confirm = el('closed'), apply = el('install-selected')
let game, files, pending = false
const repairMode = new URLSearchParams(location.search).get('repair') === '1'
if (repairMode) {
  el('install-title').textContent = 'Repair compatibility patches'
  el('pick-hint').textContent = 'Wait for the game to close. Choose your UNDER the SAND folder to review patch changes. Your mods and saves stay in place.'
  el('selection').querySelector('fieldset').hidden = true
  apply.textContent = 'Repair patches'
  const normal = document.createElement('a')
  normal.href = './#web-install'
  normal.textContent = 'Switch to full installer'
  el('pick-hint').after(normal)
}

function display(text, state = '') {
  status.textContent = text
  status.dataset.state = state
}
function fail(error) {
  const messages = {
    AbortError:'Folder selection canceled.',
    NotAllowedError:'Access was denied. Allow folder access when prompted or use the Windows installer.',
    SecurityError:'This folder is protected. Try the game’s Content folder or use the Windows installer.',
    NoModificationAllowedError:'File is in use or locked. Close the game and other installers before retrying.'
  }
  display(messages[error.name] || error.message, 'error')
}
function reset() {
  game = files = null
  guide.checked = false
  el('shortcuts-status').textContent = ''
  el('selection').hidden = true
  choices.replaceChildren()
  el('review').replaceChildren()
  el('folder-label').textContent = ''
  confirm.checked = false
  apply.disabled = true
  pick.lastChild.textContent = 'Choose game folder'
  display('')
}
function lock(value) {
  pending = value
  pick.disabled = el('forget-folder').disabled = confirm.disabled = value
  el('selection').querySelector('fieldset').disabled = value
  apply.disabled = value || !confirm.checked
}
function selected() {
  if (repairMode) return new Set()
  const set = new Set(Array.from(choices.querySelectorAll(':checked'), box => box.value))
  if (guide.checked) set.add('shortcuts')
  return set
}
function node(tag, text) {
  const child = document.createElement(tag)
  child.textContent = text
  return child
}
function review() {
  const chosen = selected()
  if (!repairMode) apply.textContent = chosen.size === 1 && guide.checked ? 'Install shortcuts' : 'Install selected mods'
  const panel = el('review')
  panel.replaceChildren()
  confirm.checked = false
  el('commit').hidden = apply.disabled = true
  display('')
  if (!chosen.size && !repairMode) return
  const result = plan(catalog, files, chosen, repairMode)
  if (result.issues.length) return display(result.issues.join(' '), 'error')
  const {patches, writes, previous, kept} = result
  panel.append(node('h4', 'Review changes'))
  if (chosen.size === 1 && chosen.has('shortcuts')) panel.append(node('p', 'Only the pause menu guide is selected. Gameplay mods and patches stay unchanged.'))
  else panel.append(node('p', patches.length ? 'Required patches · '+patches.map(p=>p.title).join(', ') : 'No patches required.'))
  if (kept.length) panel.append(node('p','Already current · '+kept.map(p=>p.title).join(', ')))
  const list = document.createElement('ul')
  for (const item of writes) {
    const existing = previous.find(p => p.file.toLowerCase() === item.file.toLowerCase())
    const line = node('li',existing ? 'Back up and replace' : 'Install')
    line.append(node('code',item.file))
    list.append(line)
  }
  for (const item of previous) {
    if (writes.some(p => p.file.toLowerCase() === item.file.toLowerCase())) continue
    const line = node('li','Back up and remove')
    line.append(node('code',item.file))
    list.append(line)
  }
  if (!list.children.length) return display(repairMode ? 'Compatibility patches are up to date. You can reopen the game.' : 'Your selection and its patches are up to date.', 'ok')
  panel.append(list)
  el('commit').hidden = false
}
function populate() {
  choices.replaceChildren()
  for (const [id, item] of Object.entries(repairMode ? {} : catalog.mods)) {
    const found = files.filter(f => f.kind === 'mod' && f.id === id)
    const current = found.length === 1 && found[0].digest === item.digest &&
      found[0].file.toLowerCase() === item.file.toLowerCase()
    const label = document.createElement('label'), box = document.createElement('input')
    box.type = 'checkbox'
    box.value = id
    label.append(box,node('strong',item.title),node('span',item.version))
    if (found.length) label.append(node('em',current ? 'Installed' : 'Different build'))
    choices.append(label)
  }
  const installed = files.filter(f => f.kind === 'addon' && f.id === 'shortcuts')
  guide.checked = false
  el('shortcuts-status').textContent = !installed.length ? '' :
    installed.length === 1 && installed[0].digest === catalog.shortcuts.digest &&
    installed[0].file.toLowerCase() === catalog.shortcuts.file.toLowerCase() ? 'Installed' : 'Different build or duplicate'
  el('folder-label').textContent = game.root.name+' · Original game PAK found'
  el('selection').hidden = false
  pick.lastChild.textContent = 'Change folder'
  review()
}
const supported = window.isSecureContext && window.showDirectoryPicker && navigator.locks && crypto.subtle
if (!supported) {
  pick.hidden = true
  el('pick-hint').textContent = 'For direct installation, open this site in desktop Chrome or Edge on Windows. You can also download the offline installer or individual PAKs.'
} else {
  for (const [kind, items] of [['mod',catalog.mods],['addon',{shortcuts:catalog.shortcuts}],['patch',{...catalog.patches, menu:catalog.menu}]]) {
    for (const [key,item] of Object.entries(items)) {
      const type = identify(item.file)
      if (type?.kind !== kind || ((kind !== 'patch' || key === 'menu') && type.id !== key) || !/^[a-f0-9]{64}$/.test(item.digest)) {
        display('Unsupported catalog. Please use a Windows installer below.', 'error')
        throw new Error('Invalid mod catalog')
      }
    }
  }
  pick.disabled = false
}
pick.onclick = async () => {
  lock(true)
  try {
    const root = await window.showDirectoryPicker({id:'uts-game',mode:'read'})
    reset()
    display('Reading installed mods…')
    game = await locate(root)
    files = await scan(game.paks)
    populate()
  } catch (error) {
    if (error.name !== 'AbortError') reset()
    fail(error)
  } finally { lock(false) }
}
el('forget-folder').onclick = reset
guide.onchange = choices.onchange = review
for (const [id, on] of [['all-mods',true],['clear-mods',false]]) {
  el(id).onclick = () => {
    if (!on) guide.checked = false
    for (const box of choices.querySelectorAll('input')) box.checked = on
    review()
  }
}
confirm.onchange = () => { apply.disabled = !confirm.checked }
function warn(event) {
  event.preventDefault()
  event.returnValue = ''
}
apply.onclick = async () => {
  if (pending || !game || !confirm.checked) return
  const chosen = selected()
  lock(true)
  window.addEventListener('beforeunload', warn)
  try {
    if (await game.root.requestPermission({mode:'readwrite'}) !== 'granted')
      throw new DOMException('Write permission denied.', 'NotAllowedError')
    const written = plan(catalog, files, chosen, repairMode).writes
    const location = await navigator.locks.request('uts-mod-install', {ifAvailable:true}, lock => {
      if (!lock) throw new Error('An install is running in another tab.')
      return install(game,catalog,chosen,files,display,repairMode)
    })
    if (location && !repairMode) {
      for (const id of chosen) {
        if (catalog.mods[id] && written.some(item => item.file === catalog.mods[id].file)) {
          window.dispatchEvent(new CustomEvent('hub-install', {detail:id}))
        }
      }
    }
    reset()
    const done = repairMode ? 'Repair verified. You can reopen the game.' : 'Installation verified.'
    display(location ? done+' Find Changes.txt and any previous PAKs in '+location+'.' : 'Already up to date.', 'ok')
  } catch (error) {
    reset()
    fail(error)
  } finally {
    window.removeEventListener('beforeunload',warn)
    lock(false)
  }
}
