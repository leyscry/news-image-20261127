import os
import sys
import shutil
import struct

def get_dimensions(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        w, h = struct.unpack('>II', data[16:24])
        return w, h, "PNG"
    elif data.startswith(b'\xff\xd8'):
        i = 2
        while i < len(data):
            if data[i] != 0xff: break
            marker = data[i+1]
            if marker in (0xc0, 0xc1, 0xc2, 0xc3, 0xc5, 0xc6, 0xc7, 0xc9, 0xca, 0xcb, 0xcd, 0xce, 0xcf):
                h, w = struct.unpack('>HH', data[i+5:i+9])
                return w, h, "JPEG"
            elif marker == 0xda: break
            else:
                length = struct.unpack('>H', data[i+2:i+4])[0]
                i += 2 + length
        raise ValueError("JPEG SOF not found")
    raise ValueError("Unknown format")

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, 'entry.png')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    if not os.path.exists(out_dir): os.makedirs(out_dir)

    with open(input_path, 'rb') as f: data = f.read()

    if len(data) > 1048576: sys.exit(1)

    try:
        w, h, fmt = get_dimensions(data)
    except Exception: sys.exit(1)
    if w != 1024 or h != 1024: sys.exit(1)

    out_path = os.path.join(out_dir, 'entry.png')
    shutil.copyfile(input_path, out_path)

    print(f"Dimensions: {w}x{h}")
    print(f"Format: {fmt}")
    print(f"Bytes: {len(data)}")
    print(f"Output: {out_path}")

if __name__ == '__main__': main()
