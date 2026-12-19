import ctypes
from ctypes import wintypes

user32 = ctypes.WinDLL(None, use_last_error=True)

user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GEtCursorPos.restype = wintypes.BOOL

point = wintypes.POINT()

def get_cursor_pos(point: wintypes.POINT) -> tuple[int, int]:
    if user32.GetCursorPos(ctypes.byref(point)):
        return 
    else:
        raise ctypes.WinError(ctypes.get_last_error())

while True:
    x, y = get_cursor_pos(point)
