import struct, zlib, math

SIZE = 512

def px(x, y):
    cx, cy = SIZE/2, SIZE/2
    # sky gradient background
    t = y / SIZE
    r = int(112 + (179-112)*t)
    g = int(197 + (229-197)*t)
    b = int(206 + (236-206)*t)
    a = 255

    # bird body circle
    br = SIZE * 0.30
    dx, dy = x - cx, y - cy
    d = math.hypot(dx, dy)
    if d < br:
        r, g, b = 255, 235, 59
        # outline
        if d > br - 6: r, g, b = 40, 30, 0
        # eye white
        ex, ey = cx + br*0.35, cy - br*0.30
        if math.hypot(x-ex, y-ey) < br*0.22:
            r, g, b = 255, 255, 255
            if math.hypot(x-ex-4, y-ey) < br*0.11:
                r, g, b = 0, 0, 0
        # beak
        if x > cx + br*0.55 and abs(y - cy) < (x - (cx+br*0.55))*0.9 and x < cx + br*1.15:
            r, g, b = 255, 111, 0
        # wing
        wx, wy = cx - br*0.15, cy + br*0.25
        if math.hypot((x-wx)*1.2, (y-wy)*1.6) < br*0.35:
            r, g, b = 240, 200, 30
    return bytes([r, g, b, a])

rows = []
for y in range(SIZE):
    row = b'\x00'
    for x in range(SIZE):
        row += px(x, y)
    rows.append(row)
raw = b''.join(rows)

def chunk(tag, data):
    c = tag + data
    return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

png = b'\x89PNG\r\n\x1a\n'
png += chunk(b'IHDR', struct.pack('>IIBBBBB', SIZE, SIZE, 8, 6, 0, 0, 0))
png += chunk(b'IDAT', zlib.compress(raw, 9))
png += chunk(b'IEND', b'')

with open('/Users/philip/icon-512.png', 'wb') as f:
    f.write(png)
print('wrote icon-512.png')
