# Concept demo: map screenshot pixels to CSS pixels via devicePixelRatio; marks resolve to the topmost containing box.
dpr = 2.0
css = lambda px: (px[0] / dpr, px[1] / dpr)
boxes = {1: (0, 0, 100, 100), 2: (50, 50, 150, 150)}               # id -> x0,y0,x1,y1 (later = on top)
def hit(pt):
    x, y = pt; return [i for i, (a, b, c, d) in boxes.items() if a <= x < c and b <= y < d][-1:]
assert css((200, 300)) == (100.0, 150.0)
assert hit(css((120, 120))) == [1, 2][-1:] and hit((10, 10)) == [1] and hit((500, 500)) == []
print("OK")
