// Run after build.py. Use the actual published bytes in an isolated in-memory folder.
import assert from 'node:assert/strict'
import {readFile} from 'node:fs/promises'
import {createHash} from 'node:crypto'
import {identify, plan, requiredPatches} from '../site/mod-plan.js'
import {locate, scan, install} from '../site/game-files.js'

const site = new URL('../site/', import.meta.url)
const html = await readFile(new URL('index.html', site), 'utf8')
const catalog = JSON.parse(html.match(/<script id="mod-catalog" type="application\/json">([^<]+)</)[1])
const keys = ['uttaf', 'utssierra', 'utswagon', 'utskangaroo', 'utsroadrituals']
// Windows selection bits stay fixed when the public display order changes.
const displayOrder = ['uttaf', 'utsroadrituals', 'utskangaroo', 'utssierra', 'utswagon']
assert.deepEqual(Object.keys(catalog.mods), displayOrder)
assert.equal(catalog.mods.utssierra.title, 'Sierra')
for (const [i,slug] of ['tweaks-and-fixes','road-rituals','kangaroo','sierra','wagon'].entries()) {
  const id = displayOrder[i]
  const name = id+'_'+catalog.mods[id].version.split(' ')[0]+'_Installer.zip'
  const detail = await readFile(new URL(slug+'.html',site),'utf8')
  const digest = createHash('sha256').update(await readFile(new URL('downloads/'+name,site))).digest('hex')
  if (detail.includes('<code>'+name+'</code> · <code>')) assert(detail.includes('<code>'+name+'</code> · <code>'+digest+'</code>'))
}
assert.deepEqual([...html.matchAll(/<h3><a href="([^"]+)">/g)].slice(0,5).map(m => m[1]),
  ['tweaks-and-fixes.html', 'road-rituals.html', 'kangaroo.html', 'sierra.html', 'wagon.html'])
// Windows installer patch sets, indexed by the five selection bits above.
const expected = [
  '', '', '', 'trucks', 'stock', 'tweaks', 'sierra', 'trucks+tweaks',
  '', 'spare', '', 'spare+trucks', 'camper', 'camper+spare', 'camper', 'camper+spare+trucks',
  '', '', '', 'trucks', 'stock', 'tweaks', 'sierra', 'trucks+tweaks',
  'cat', 'cat+spare', 'cat', 'cat+spare+trucks', 'camper+cat', 'camper+cat+spare',
  'camper+cat', 'camper+cat+spare+trucks'
]
const stock = 'UnderTheSandREDUX-WindowsNoEditor.pak'
const custom = 'UnderTheSand_MyCar_42_P.pak'
const assets = new Map()
for (const entry of [...Object.values(catalog.mods), ...Object.values(catalog.patches), catalog.menu]) {
  assert(identify(entry.file))
  assets.set(entry.file, await readFile(new URL('downloads/'+entry.file, site)))
}
const shortcut = catalog.shortcuts.file
assert.deepEqual(identify(shortcut), {kind:'addon', id:'shortcuts'})
assets.set(shortcut, await readFile(new URL('addons/'+shortcut, site)))
const menuCopy = catalog.menu.file.replace('.pak',' (1).pak')
assert.deepEqual(identify(menuCopy), {kind:'patch', id:'menu'})
let brokenDownload
globalThis.fetch = async url => {
  const name = decodeURIComponent(url.split('/').pop())
  assert.equal(url, (name === shortcut ? 'addons/' : 'downloads/') + name)
  assert(assets.has(name))
  return new Response(name === brokenDownload ? 'corrupt' : assets.get(name))
}

class Directory {
  children = new Map()
  kind = 'directory'
  constructor(name) { this.name = name }
  values() { return this.children.values() }
  isSameEntry(other) { return other === this }
  removeEntry(name) { assert(this.children.delete(name)) }
  find(name, create, make) {
    if (!this.children.has(name) && create) this.children.set(name, make())
    if (!this.children.has(name)) throw new DOMException(name, 'NotFoundError')
    return this.children.get(name)
  }
  getDirectoryHandle(name, {create}={}) {
    return this.find(name, create, () => new Directory(name))
  }
  getFileHandle(name, {create}={}) {
    return this.find(name, create, () => {
      let file = new Blob()
      return {
        name, kind:'file', getFile:() => file,
        createWritable:() => {
          let pending
          return {
            write:bytes => { pending = new Blob([bytes]) },
            close:() => {
              if (this.failOnce === name) {
                delete this.failOnce
                throw new Error('simulated write failure')
              }
              file = pending
            },
            async abort() {}
          }
        }
      }
    })
  }
  add(name, data) {
    const writer = this.getFileHandle(name,{create:true}).createWritable()
    writer.write(data)
    writer.close()
  }
  text(name) { return this.getFileHandle(name).getFile().text() }
}
async function gameFolder() {
  const root = new Directory('UNDER the SAND')
  const project = root.getDirectoryHandle('UnderTheSandREDUX', {create:true})
  const content = project.getDirectoryHandle('Content', {create:true})
  const paks = content.getDirectoryHandle('Paks', {create:true})
  paks.add(stock,'stock')
  paks.add(custom,'custom')
  return locate(root)
}
async function apply(game, mods, reviewed) {
  return install(game, catalog, mods, reviewed || await scan(game.paks), () => {})
}
for (const [mask, patches] of expected.entries()) {
  const mods = new Set(keys.filter((_,i) => mask & (1<<i)))
  const game = await gameFolder()
  assert.equal([...requiredPatches(mods)].sort().join('+'), patches)
  if (!mask) {
    await assert.rejects(apply(game,mods), /Select a mod/)
    continue
  }
  assert(await apply(game,mods))
  const names = [...mods].map(id => catalog.mods[id].file)
  names.push(catalog.menu.file)
  for (const key of patches.split('+').filter(Boolean)) names.push(catalog.patches[key].file)
  assert.deepEqual([...game.paks.children.keys()].sort(), [stock,custom,...names].sort())
  assert.equal(await apply(game,mods), null)
  assert.equal(await game.paks.text(stock),'stock')
  assert.equal(await game.paks.text(custom),'custom')
}
console.log('32 selections, verified downloads and repeat installs passed')

const game = await gameFolder()
const {paks,content} = game
assert.equal((await locate(content)).paks,paks)
await assert.rejects(locate(paks), /parent Content/)
await assert.rejects(locate(new Directory('Desktop')), /Original game PAK/)
paks.add('.modhub.lock','')
await assert.rejects(scan(paks), /Another installer/)
paks.removeEntry('.modhub.lock')
const wagon = catalog.mods.utswagon.file
const wagonOnly = new Set(['utswagon'])
brokenDownload = catalog.patches.stock.file
await assert.rejects(apply(game,wagonOnly), /verification failed/)
assert.equal(content.children.size,1)
assert.equal(paks.children.size,2)
brokenDownload = null
const reviewed = await scan(paks)
paks.add(wagon,'modified')
await assert.rejects(apply(game,wagonOnly,reviewed), /folder changed/)
const duplicate = wagon.replace('.pak',' (1).pak')
paks.add(duplicate,'duplicate')
const tweaksOnly = new Set(['uttaf'])
assert.equal(plan(catalog,await scan(paks),tweaksOnly).issues.length,1)
await assert.rejects(apply(game,tweaksOnly), /Wagon/)
paks.failOnce = catalog.patches.stock.file
await assert.rejects(apply(game,wagonOnly), /Changes rolled back/)
assert.equal(await paks.text(wagon),'modified')
assert.equal(await paks.text(duplicate),'duplicate')
assert.equal(paks.children.size,4)
const location = await apply(game,wagonOnly)
const backup = content.getDirectoryHandle('ModHubBackups').getDirectoryHandle(location.split('/').pop())
assert.equal(await backup.text(wagon),'modified')
assert.equal(await backup.text(duplicate),'duplicate')
assert((await backup.text('Changes.txt')).includes(duplicate))
assert(!paks.children.has(duplicate))
assert(paks.children.has(catalog.patches.stock.file))
paks.add(menuCopy,'duplicate')
paks.add(catalog.menu.file,'stale menu')
brokenDownload = catalog.menu.file
await assert.rejects(apply(game,tweaksOnly), /verification failed/)
assert.equal(await paks.text(catalog.menu.file),'stale menu')
brokenDownload = null
await apply(game,tweaksOnly)
assert(!paks.children.has(menuCopy))
assert.equal(await apply(game,tweaksOnly), null)
assert(paks.children.has(wagon))
assert(!paks.children.has(catalog.patches.stock.file))
assert(paks.children.has(catalog.patches.tweaks.file))
paks.removeEntry(stock)
await assert.rejects(locate(content), /Original game PAK/)
console.log('Folder validation, corrupt download, changed files, rollback, backups and patch replacement passed')

async function repair(game, set = new Set()) {
  return install(game, catalog, set, await scan(game.paks), () => {}, true)
}
for (const [mask, patches] of expected.entries()) {
  const game = await gameFolder()
  const mods = new Set(keys.filter((_,i) => mask & (1<<i)))
  if (mask) await apply(game,mods)
  const {paks} = game
  paks.add(catalog.menu.file,'leave menu alone')
  for (const {file} of Object.values(catalog.patches)) {
    if (paks.children.has(file)) paks.removeEntry(file)
    else paks.add(file, 'obsolete')
  }
  paks.add('UnderTheSand_Kangaroo080_Wagon_43_P.pak','retired')
  paks.add('UnderTheSand_BaronCombined_v36.1_35_P.pak','retired')
  paks.add(catalog.patches.camper.file.replace('.pak',' (1).pak'),'browser duplicate')
  await assert.rejects(repair(game,wagonOnly), /cannot install mods/)
  assert(await repair(game))
  const wanted = [...mods].map(id => catalog.mods[id].file)
  for (const key of patches.split('+').filter(Boolean)) wanted.push(catalog.patches[key].file)
  assert.deepEqual([...paks.children.keys()].sort(),[stock,custom,catalog.menu.file,...wanted].sort())
  assert.equal(await paks.text(catalog.menu.file),'leave menu alone')
  assert.equal(await repair(game),null)
  paks.add(wagon,'different build')
  await assert.rejects(repair(game), /Repair stopped/)
  assert.equal(await paks.text(wagon),'different build')
}
console.log('Patch-only browser repair passed all 32 combinations including orphaned patches')

const guideOnly = new Set(['shortcuts'])
for (const [mask, patches] of expected.entries()) {
  const game = await gameFolder()
  const mods = new Set(keys.filter((_,i) => mask & (1<<i)))
  const selected = new Set([...mods, 'shortcuts'])
  const expectedFiles = [stock,custom,shortcut, ...[...mods].map(id => catalog.mods[id].file)]
  if (mask) expectedFiles.push(catalog.menu.file)
  for (const key of patches.split('+').filter(Boolean)) expectedFiles.push(catalog.patches[key].file)
  assert(await apply(game, selected))
  assert.deepEqual([...game.paks.children.keys()].sort(),expectedFiles.sort())
  assert.equal(await apply(game,selected),null)
  assert.equal(await repair(game),null)
  assert(game.paks.children.has(shortcut))
}
{
  const game = await gameFolder()
  const {paks, content} = game
  const duplicateGuide = shortcut.replace('.pak',' (1).pak')
  paks.add(shortcut,'custom guide')
  paks.add(duplicateGuide,'second')
  await apply(game,new Set(keys))
  assert.equal(await paks.text(shortcut),'custom guide')
  assert.equal(await repair(game),null)
  paks.removeEntry(catalog.patches.camper.file)
  brokenDownload = shortcut
  await assert.rejects(apply(game,guideOnly), /verification failed/)
  assert.equal(await paks.text(shortcut),'custom guide')
  brokenDownload = null
  const location = await apply(game,guideOnly)
  const backup = content.getDirectoryHandle('ModHubBackups').getDirectoryHandle(location.split('/').pop())
  assert.equal(await backup.text(shortcut),'custom guide')
  assert.equal(await backup.text(duplicateGuide),'second')
  assert(!paks.children.has(duplicateGuide))
  assert(!paks.children.has(catalog.patches.camper.file))
  assert.equal(await apply(game,guideOnly),null)
  assert(await repair(game))
  assert.equal(await apply(game,new Set([...keys,'shortcuts'])),null)
}
console.log('Optional Spawn Shortcuts passed all 32 combinations, isolation, duplicate and backup checks')
