(() => {
  const one = s => document.querySelector(s)
  const all = s => [...document.querySelectorAll(s)]
  const grid = one('#mods .grid')
  if (grid) {
    const form = one('nav form')
    const query = form.elements.q
    const mods = all('.project')
    const tools = all('.tool')
    const category = one('#category')
    const sort = one('#sort')
    const view = list => {
      grid.classList.toggle('list', list)
      one('#grid-view').setAttribute('aria-pressed', !list)
      one('#list-view').setAttribute('aria-pressed', list)
    }
    one('#grid-view').onclick = () => view(false)
    one('#list-view').onclick = () => view(true)
    const refresh = () => {
      const keywords = query.value.toLowerCase().trim().split(/\s+/)
      const visible = item => keywords.every(word =>
        (item.dataset.name + ' ' + item.textContent).toLowerCase().includes(word))
      const ordered = mods.slice()
      if (sort.selectedIndex === 1) ordered.sort((a,b) => b.dataset.date.localeCompare(a.dataset.date))
      if (sort.selectedIndex === 2) ordered.sort((a,b) => a.dataset.name.localeCompare(b.dataset.name))
      if (sort.selectedIndex === 3) ordered.sort((a,b) => (totals[b.dataset.id] || 0) - (totals[a.dataset.id] || 0))
      for (const mod of ordered) {
        mod.hidden = !visible(mod) || Boolean(category.value && category.value !== mod.dataset.category)
        grid.append(mod)
      }
      tools.forEach(t => t.hidden = !visible(t))
      const count = mods.filter(m => !m.hidden).length
      const toolCount = tools.filter(t => !t.hidden).length
      one('#tools').hidden = !toolCount
      one('#results').textContent = keywords[0] || category.value
        ? (count || toolCount ? 'Mods found · '+count+'　 Tools found · '+toolCount : 'No results. Try a different search or category.')
        : ''
    }
    let totals = {}
    window.addEventListener('hub-counts', e => {
      totals = e.detail
      if (sort.selectedIndex === 3) refresh()
    })
    query.value = new URLSearchParams(location.search).get('q') || ''
    query.oninput = category.onchange = sort.onchange = refresh
    form.onsubmit = e => {
      e.preventDefault()
      refresh()
      one('#mods').scrollIntoView()
    }
    for (const link of all('a[href="#tools"],a[href="#mods"]')) {
      link.addEventListener('click', () => { query.value=''; category.value=''; refresh() })
    }
    refresh()
    if (query.value && !location.hash) one("#mods").scrollIntoView()
    const mark = () => {
      const links = all('.tabs a[href^="#"]')
      const active = links.find(a=>a.hash === location.hash) || links[0]
      for (const a of links) {
        if (a === active) a.setAttribute('aria-current', 'location')
        else a.removeAttribute('aria-current')
      }
    }
    mark()
    addEventListener('hashchange', mark)
  }
  const tabs = one('.project-tabs')
  if (tabs) {
    const panels = all('.pane')
    const links = [...tabs.querySelectorAll('a[href^="#"]')]
    function activate() {
      const target = document.getElementById(location.hash.slice(1))
      const panel = target?.closest('.pane') || panels[0]
      panels.forEach(p => p.hidden = p !== panel)
      const current = target?.closest('.manual') ? links.at(-1) : links[panels.indexOf(panel)]
      for (const link of links) {
        if (link === current) link.setAttribute('aria-current','location')
        else link.removeAttribute('aria-current')
      }
      if (target?.closest('.pane')) tabs.scrollIntoView()
      else if (target) requestAnimationFrame(() => target.scrollIntoView())
    }
    activate()
    addEventListener('hashchange',activate)
  }
})()
