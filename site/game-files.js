import { identify, plan } from './mod-plan.js'

const stock = 'UnderTheSandREDUX-WindowsNoEditor.pak'
const changed = 'The game folder changed. Choose it again to review a fresh file list.'
const busy = 'Another installer may be running. Close it before trying again.'

async function hash(bytes) {
  const digest = await crypto.subtle.digest('SHA-256', bytes)
  return Array.from(new Uint8Array(digest), x => x.toString(16).padStart(2, '0')).join('')
}

async function fileIn(dir, name) {
  try {
    return await (await dir.getFileHandle(name)).getFile()
  } catch (error) {
    if (error.name === 'NotFoundError') return null
    throw error
  }
}

export async function locate(root) {
  try {
    const name = root.name.toLowerCase()
    if (name === 'paks') throw new Error('Choose the parent Content folder so backups stay outside Paks.')
    let content = root
    if (name !== 'content') {
      const project = name === 'underthesandredux' ? root : await root.getDirectoryHandle('UnderTheSandREDUX')
      content = await project.getDirectoryHandle('Content')
    }
    const paks = await content.getDirectoryHandle('Paks')
    if (!(await fileIn(paks, stock))?.size) throw new DOMException('Missing PAK', 'NotFoundError')
    return {root, content, paks}
  } catch (error) {
    if (!['TypeMismatchError','NotFoundError'].includes(error.name)) throw error
    throw new Error('Original game PAK not found. Choose Steam → steamapps → common → UNDER the SAND.')
  }
}

export async function scan(paks) {
  if (await fileIn(paks, '.modhub.lock')) throw new Error(busy)
  const files = []
  for await (const entry of paks.values()) {
    const type = identify(entry.name)
    if (!type) continue
    if (entry.kind !== 'file') throw new Error('A folder has a mod filename. Check '+entry.name+'.')
    const file = await entry.getFile()
    // Do not read enormous or unexpected local archives into memory.
    if (file.size > 128*1024*1024) throw new Error('Unexpectedly large PAK. Check '+entry.name+' manually.')
    files.push({...type, file:entry.name, digest:await hash(await file.arrayBuffer())})
  }
  return files.sort((a,b) => a.file < b.file ? -1 : 1)
}

async function write(dir, name, data, expected) {
  const stream = await (await dir.getFileHandle(name, {create:true})).createWritable()
  try {
    await stream.write(data)
    await stream.close()
  } catch (error) {
    await stream.abort().catch(() => {})
    throw error
  }
  const stored = await fileIn(dir, name)
  if (!stored || await hash(await stored.arrayBuffer()) !== expected) {
    throw new Error('Could not verify '+name+'.')
  }
}

async function check(dir, name, expected) {
  const current = await fileIn(dir, name)
  if (!expected && !current) return
  if (!current || !expected || await hash(await current.arrayBuffer()) !== expected) throw new Error(changed)
  return current
}

async function download(item) {
  const path = identify(item.file)?.kind === 'addon' ? 'addons/' : 'downloads/'
  const response = await fetch(path+encodeURIComponent(item.file), {cache:'no-store', redirect:'error'})
  if (!response.ok) throw new Error('Download failed for '+item.title+'. Try again.')
  const bytes = await response.arrayBuffer()
  if (await hash(bytes) !== item.digest) {
    throw new Error('Download verification failed for '+item.title+'. Reload the catalog and try again.')
  }
  return bytes
}

// Only verified catalog entries can be download targets. Unknown game files,
// including third-party PAKs and saves, are never part of the change list.
export async function install(game, catalog, selected, files, progress, repairOnly = false) {
  const {root, content, paks} = game
  const {previous, writes, issues} = plan(catalog, files, selected, repairOnly)
  if (issues.length || (!repairOnly && !selected.size)) throw new Error(issues[0] || 'Select a mod first.')
  if (!previous.length && !writes.length) return null

  const payload = new Map()
  for (const item of writes) {
    progress('Downloading and verifying '+item.title+'…')
    payload.set(item.file, await download(item))
  }
  const reviewed = JSON.stringify(files)
  async function recheck() {
    const current = await locate(root)
    if (!await current.paks.isSameEntry(paks) || JSON.stringify(await scan(paks)) !== reviewed)
      throw new Error(changed)
  }
  await recheck()
  const id = 'Web-'+new Date().toISOString().replace(/[:.]/g,'-')+'-'+crypto.randomUUID().slice(0,8)
  const location = 'Content/ModHubBackups/'+id
  const backups = await content.getDirectoryHandle('ModHubBackups', {create:true})
  const backup = await backups.getDirectoryHandle(id, {create:true})
  const changes = []
  for (const old of previous) {
    progress('Backing up '+old.file+'…')
    const file = await check(paks, old.file, old.digest)
    await write(backup, old.file, file, old.digest)
  }
  const receipt = ['Baron’s Mod Hub • Planned changes', 'Close the game before restoring.',
    'Remove these installed files from Content/Paks:', ...writes.map(item => item.file),
    'Restore these previous files from this folder:', ...previous.map(item => item.file)]
  const text = new TextEncoder().encode(receipt.join('\r\n'))
  await write(backup, 'Changes.txt', text, await hash(text))
  await recheck()

  const replaced = new Set()
  try {
    for (const item of writes) {
      const old = previous.find(f => f.file.toLowerCase() === item.file.toLowerCase())
      const name = old?.file || item.file
      if (old) replaced.add(old)
      progress('Installing '+item.title+'…')
      await check(paks, name, old?.digest)
      changes.push({name, old, digest:item.digest})
      await write(paks, name, payload.get(item.file), item.digest)
    }
    for (const old of previous) {
      if (replaced.has(old)) continue
      await check(paks, old.file, old.digest)
      await paks.removeEntry(old.file)
      changes.push({name:old.file, old})
    }
    progress('Checking installed mods and patches…')
    const after = plan(catalog, await scan(paks), selected, repairOnly)
    if (after.issues.length || after.writes.length || after.previous.length) throw new Error(changed)
    return location
  } catch (error) {
    let recovered = true
    for (const {name, old, digest} of changes.reverse()) {
      try {
        const current = await fileIn(paks,name)
        const actual = current && await hash(await current.arrayBuffer())
        if (old && actual === old.digest) continue
        // Never undo another writer's changes.
        if (current?.size && actual !== digest) throw new Error(changed)
        if (old) {
          const saved = await check(backup, old.file, old.digest)
          await write(paks, old.file, saved, old.digest)
        } else if (current) await paks.removeEntry(name)
      } catch { recovered = false }
    }
    const result = recovered ? 'Changes rolled back.' : 'Recovery needed. Check Paks and restore the backups before playing.'
    throw new Error(error.message+' '+result+' See '+location+'.')
  }
}
