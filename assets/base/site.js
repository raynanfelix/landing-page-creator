const motion = matchMedia('(prefers-reduced-motion: reduce)')
document.querySelectorAll('.track').forEach(track => {
  const items = [...track.children]
  if (items.length < 2) return
  let running = false, visible = false, held = false, paused = false
  let x = 0, last = 0, frame
  function tick(now) {
    const copy = track.querySelector('[data-copy]')
    const cycle = copy ? copy.offsetLeft - items[0].offsetLeft : 0
    if (cycle) {
      x = (x + Math.min(50, now - last) * .075) % cycle
      track.scrollLeft = x
    }
    last = now
    frame = requestAnimationFrame(tick)
  }
  function sync() {
    cancelAnimationFrame(frame)
    running = visible && !document.hidden && !motion.matches && !held && !paused
    track.classList.toggle('running', running)
    if (!running) return
    last = performance.now()
    x = track.scrollLeft
    frame = requestAnimationFrame(tick)
  }
  function configure() {
    track.querySelectorAll('[data-copy]').forEach(el => el.remove())
    if (!motion.matches) {
      for (const item of Array.from({length: Math.max(1, Math.ceil(6/items.length))}, () => items).flat()) {
        const copy = item.cloneNode(true)
        copy.dataset.copy = ''
        copy.setAttribute('aria-hidden','true')
        track.append(copy)
      }
    }
    sync()
  }
  track.addEventListener('pointerdown', e => {
    held = true
    track.setPointerCapture(e.pointerId)
    sync()
  })
  track.addEventListener('lostpointercapture', () => {held = false; sync()})
  track.addEventListener('keydown', e => {
    if (![' ', 'ArrowRight', 'ArrowLeft'].includes(e.key)) return
    e.preventDefault()
    paused = e.key === ' ' ? !paused : true
    sync()
    if (e.key !== ' ') {
      const positions = Array.from(track.children, el => el.offsetLeft - items[0].offsetLeft)
      const right = e.key === 'ArrowRight'
      const next = (right ? positions : positions.reverse()).find(pos =>
        right ? pos > track.scrollLeft + 1 : pos < track.scrollLeft - 1)
      track.scrollLeft = next ?? (right ? track.scrollWidth : 0)
    }
  })
  track.setAttribute('aria-description','Espaço pausa ou retoma. Use as setas para navegar.')
  track.addEventListener('blur', () => {paused = false; sync()})
  document.addEventListener('visibilitychange', sync)
  motion.addEventListener('change', configure)
  new IntersectionObserver(([entry]) => {visible = entry.isIntersecting; sync()}).observe(track)
  configure()
})
