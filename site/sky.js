// The visitor's wall clock drives an illustrated day, without requesting location.
(() => {
  const hero = document.querySelector('.hero')
  const scene = hero.querySelector('.road')
  const stars = scene.querySelector('#stars')
  const orb = scene.querySelector('#orb')
  const craters = scene.querySelector('#craters')
  const colors = ['sky-top','sky-base','distance','mesa','rock','sand','shadow','road','lines','poles','light']
  const night = '0a122c 314775 293758 222843 171c37 283654 1a2541 101627 c5d8ea 0c1224 fff4d8'
  const twilight = '292751 b36164 7c4959 553347 38273e 754550 452c45 261e31 ffc38a 21192c ffe5b4'
  const dawn = 'df8160 ffe098 d66d48 9d4338 693033 ea8650 a44037 3b2a33 ffde92 412936 fff1b0'
  const day = 'ee9252 ffd88b d77c46 af5134 733831 ed904c a44a32 382e30 ffd079 422e2c ffefaf'
  const noon = '75bde2 ffe4a2 e99956 ba5f38 833833 f4aa5e bf6440 453735 ffe5a5 4b3430 fff8c5'
  const palettes = [
    [0,night],[4.5,night],[5.7,twilight],[6.5,dawn],[8,day],[12,noon],
    [16,day],[17.6,dawn],[18.4,twilight],[20,night],[24,night]
  ].map(([hour, list]) => [hour, list.split(' ').map(hex => hex.match(/../g).map(n => parseInt(n,16)))])
  // Fixed sky positions keep the stars still as the clock advances.
  for (let i=1; i<=94; i++) {
    const dot = document.createElementNS(scene.namespaceURI,'circle')
    dot.setAttribute('cx',(i * 761.13) % 1600)
    dot.setAttribute('cy',(i*i * 39.61) % 215)
    dot.setAttribute('r',i % 8 === 0 ? 2.1 : 1.1)
    dot.setAttribute('opacity',.35 + (i % 7) / 11)
    stars.append(dot)
  }
  function update() {
    const now = new Date()
    const hour = now.getHours() + now.getMinutes()/60
    const next = palettes.findIndex(([h]) => h > hour)
    const [a, start] = palettes[next-1], [b, end] = palettes[next]
    const t = (hour-a)/(b-a)
    colors.forEach((key,i) => {
      const rgb = start[i].map((v,k) => Math.round(v+(end[i][k]-v)*t))
      hero.style.setProperty('--'+key, 'rgb('+rgb.join(',')+')')
    })
    const daylight = hour >= 6 && hour < 18
    const phase = ((hour+6)%12)/12
    const dark = !daylight
    // Soften the sky behind the lettering as it crosses mid-tones at twilight.
    const twilightMix = Math.max(0, 1-Math.abs(Math.abs(hour-12)-6)/.65)
    hero.style.setProperty('--wash', dark ? '#17152e' : '#fff0bf')
    hero.style.setProperty('--mix', .53*twilightMix)
    hero.style.setProperty('--ink', dark ? '#fff4d8' : '#241b1b')
    hero.style.setProperty('--shade', dark ? '#17152e' : '#fff0bf82')
    stars.setAttribute('opacity',Math.max(0,Math.min(1,(Math.abs(hour-12)-5.85)/1.35)))
    craters.setAttribute('opacity',daylight ? 0 : .56)
    // Keep the arc within the visible portion of the scene on narrow screens.
    const width = scene.clientWidth
    if (!width) return
    const mobile = hero.clientWidth < 701
    const x = .72*(width-hero.clientWidth) + hero.clientWidth*(mobile ? .735+.23*phase : .57+.24*phase)
    const radius = (daylight ? 94 : 51) * (mobile ? .51 : 1)
    const y = 297-195*Math.sin(Math.PI*phase)
    const sx = radius/98 * (scene.clientHeight/360) / (width/1600)
    orb.setAttribute('transform','translate('+x*1600/width+' '+y+') scale('+sx+' '+radius/98+')')
  }
  update()
  setInterval(update,60000)
  document.addEventListener('visibilitychange',update)
  window.addEventListener('pageshow',update)
  if (window.ResizeObserver) new ResizeObserver(update).observe(hero)
})()
