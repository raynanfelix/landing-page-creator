const motion = matchMedia('(prefers-reduced-motion: reduce)')
document.querySelectorAll('.track').forEach(track => {
  const items = [...track.children]
  if (items.length < 2) return
  const reviews = track.classList.contains('reviews')
  const stride = () => items[1].offsetLeft - items[0].offsetLeft
  let running = false, visible = false, held = false, paused = false
  let x = 0, last = 0, frame, timer
  function tick(now) {
    const cycle = stride() * items.length
    if (cycle) {
      x = (x + Math.min(50, now - last) * .075) % cycle
      track.scrollLeft = x
    }
    last = now
    frame = requestAnimationFrame(tick)
  }
  function sync() {
    clearInterval(timer)
    cancelAnimationFrame(frame)
    running = visible && !document.hidden && !motion.matches && !held && !paused
    track.classList.toggle('running', running)
    if (!running) return
    if (reviews) {
      timer = setInterval(() => {
        const next = (Math.round(track.scrollLeft / stride()) + 1) % items.length
        track.scrollTo({left:next * stride(), behavior:'smooth'})
      }, 4500)
    } else {
      last = performance.now()
      x = track.scrollLeft
      frame = requestAnimationFrame(tick)
    }
  }
  function configure() {
    track.querySelectorAll('[data-copy]').forEach(el => el.remove())
    if (!reviews && !motion.matches) {
      for (const item of items) {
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
    if (e.key !== ' ') track.scrollLeft += stride() * (e.key === 'ArrowRight' ? 1 : -1)
  })
  track.setAttribute('aria-description','Espaço pausa ou retoma. Use as setas para navegar.')
  track.addEventListener('blur', () => {paused = false; sync()})
  document.addEventListener('visibilitychange', sync)
  motion.addEventListener('change', configure)
  new IntersectionObserver(([entry]) => {visible = entry.isIntersecting; sync()}).observe(track)
  configure()
})
