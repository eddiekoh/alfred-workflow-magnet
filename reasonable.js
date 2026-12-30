// "Reasonable Size": 60% of the screen (at most 1025 x 900), centred, like Raycast.
// Magnet has no shortcut for this, so the front window is resized directly.
ObjC.import("AppKit")

function run() {
  const front = Application("System Events").processes.whose({ frontmost: true })[0]
  const win = front.windows[0]
  const [x, y] = win.position()
  const [w, h] = win.size()

  // AppKit measures from the bottom left, window positions from the top left
  const screens = $.NSScreen.screens.js
  const top = screens[0].frame.size.height
  const areas = screens.map(s => {
    const v = s.visibleFrame
    return { x: v.origin.x, y: top - v.origin.y - v.size.height, w: v.size.width, h: v.size.height }
  })

  // Use the screen that holds most of the window
  const overlap = a =>
    Math.max(0, Math.min(x + w, a.x + a.w) - Math.max(x, a.x)) *
    Math.max(0, Math.min(y + h, a.y + a.h) - Math.max(y, a.y))
  const area = areas.reduce((best, a) => (overlap(a) > overlap(best) ? a : best))

  win.size = [Math.min(Math.round(area.w * 0.6), 1025), Math.min(Math.round(area.h * 0.6), 900)]
  // Some apps have a minimum size, so centre using the size the window really got
  const [newW, newH] = win.size()
  win.position = [Math.round(area.x + (area.w - newW) / 2), Math.round(area.y + (area.h - newH) / 2)]
}
