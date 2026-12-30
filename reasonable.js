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

  const want = [Math.min(Math.round(area.w * 0.6), 1025), Math.min(Math.round(area.h * 0.6), 900)]
  const centre = ([cw, ch]) => [Math.round(area.x + (area.w - cw) / 2), Math.round(area.y + (area.h - ch) / 2)]

  const off = size => Math.abs(size[0] - want[0]) > 20 || Math.abs(size[1] - want[1]) > 20

  // Resize and move once, with no pauses, so it happens in one quick step
  win.size = want
  win.position = centre(want)
  let got = win.size()
  // Some apps ignore the first request: only then try again
  if (off(got)) {
    delay(0.1)
    win.size = want
    got = win.size()
    // Centre using the size the window really got
    win.position = centre(got)
  }

  // Say so if the app refused the size, instead of failing silently
  if (off(got)) {
    const me = Application.currentApplication()
    me.includeStandardAdditions = true
    me.displayNotification(`Asked for ${want.join(" x ")}, got ${got.join(" x ")}`, {
      withTitle: `${front.name()} did not resize`
    })
  }
}
