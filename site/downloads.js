const endpoint = 'https://utsmods-downloads.21baronth.workers.dev/'
const counters = [...document.querySelectorAll('[data-count]')]
const totals = {}
const format = new Intl.NumberFormat('en-US')
const recent = new Map()

async function update(id) {
  try {
    const response = await fetch(endpoint + (id || 'counts'), {
      method: id ? 'POST' : 'GET', credentials: 'omit', referrerPolicy: 'no-referrer',
      keepalive: !!id, signal: AbortSignal.timeout(8000)
    })
    if (!response.ok) throw Error()
    const counts = await response.json()
    for (const [key, n] of Object.entries(counts)) {
      if (Number.isSafeInteger(n) && n >= 0) totals[key] = Math.max(n, totals[key] || 0)
    }
    window.dispatchEvent(new CustomEvent('hub-counts', {detail: totals}))
  } catch {
    // Counters are optional. Never block a download or retry a potentially recorded POST.
  }
  for (const counter of counters) {
    const n = totals[counter.dataset.count]
    counter.lastChild.textContent = n === 1 ? ' download' : ' downloads'
    counter.querySelector('.number').textContent = n === undefined ? '—' : format.format(n)
  }
}

if (counters.length) {
  update()
  function track(event) {
    const id = event.target.closest('a[data-download]')?.dataset.download
    if (!id || !event.isTrusted || event.defaultPrevented) return
    const now = Date.now()
    if (now - (recent.get(id) || 0) < 2000) return
    recent.set(id, now)
    update(id)
  }
  document.addEventListener('click', track)
  document.addEventListener('auxclick', e => { if (e.button === 1) track(e) })
  window.addEventListener('hub-install', e => update(e.detail))
}
