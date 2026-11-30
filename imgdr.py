# imghdr backport for Python 3.13
def what(filename, h=None):
    if h is None:
        with open(filename, 'rb') as f:
            h = f.read(32)
    if h.startswith(b'\x89PNG'):
        return 'png'
    if h.startswith(b'\xff\xd8'):
        return 'jpeg'
    if h.startswith(b'GIF87a') or h.startswith(b'GIF89a'):
        return 'gif'
    if h.startswith(b'BM'):
        return 'bmp'
    if h.startswith(b'RIFF') and h[8:12] == b'WEBP':
        return 'webp'
    return None

def test():
    return None
