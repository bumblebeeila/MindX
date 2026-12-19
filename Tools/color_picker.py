import os
import time
import ctypes
from ctypes import wintypes
from typing import NamedTuple

type RGB = tuple[int, int, int]

class Keys(NamedTuple):
    alt:   bool
    lmb:   bool
    win:   bool
    ctrl:  bool
    space: bool

def main():

# Native C/C++ signature
## BOOL GetCursorPos(LPPOINT lpPoint); ( BOOL = Windows boolean (32-bit integer) ) ( LPPOINT = Pointer to a POINT )
## HDC GetDC(HWND hWnd); ( HWND = Handle to a window ) ( HDC = Handle to a device context )
## COLORREF GetPixel(HDC hdc, int x, int y); ( COLORREF = represented by an unsigned 32-bit integer ) ( On failure, it returns 0xFFFFFFFF )
## int ReleaseDC(HWND hWnd, HDC hDC);
## SHORT GetAsyncKeyState(int vKey); ( Bit 15 indicates whether the key is currently held down )
#

# region setup(?)

    VK_LWIN  = 0x5B
    VK_RWIN  = 0x5C
    VK_ALT   = 0x12
    VK_LMB   = 0x01
    VK_SPACE = 0x20
    VK_CTRL  = 0x11

    lmb_was_down: bool = False
    ctrl_was_down: bool = False

    sampling: bool = True

    default_color: RGB = (0, 0, 0)

    pos: wintypes.POINT      = wintypes.POINT() # Structure containing x and y
    color: int = -1

    width, height = os.get_terminal_size()

    colors: list[str] = []
    frame: list[str] = []
    lines: list[str] = []

# region windowStuffs(?)
    user32 = ctypes.WinDLL("user32", use_last_error=True) # cursor, windows, keyboard and mouse input.
    gdi32 = ctypes.WinDLL("gdi32", use_last_error=True) # graphics, device contexts and pixel information.

    # The argtypes and restype properties tell Python about the native function's parameter and return types. 
    # This is particularly important for handles on 64-bit Windows.

    user32.GetCursorPos.argtypes = [wintypes.LPPOINT]
    user32.GetCursorPos.restype = wintypes.BOOL

    user32.GetDC.argtypes = [wintypes.HWND]
    user32.GetDC.restype = wintypes.HDC

    gdi32.GetPixel.argtypes = [
        wintypes.HDC,
        ctypes.c_int,
        ctypes.c_int
    ]
    gdi32.GetPixel.restype = wintypes.COLORREF

    user32.ReleaseDC.argtypes = [
        wintypes.HWND,
        wintypes.HDC
    ]
    user32.ReleaseDC.restype = ctypes.c_int

    user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
    user32.GetAsyncKeyState.restype = ctypes.c_short
#endregion

    def to_rgb(val: int) -> RGB:
        return (val & 0xFF, (val >> 8) & 0xFF, (val >> 16) & 0xFF)

    def to_hex(color_rgb: RGB) -> str:
        r, g, b = color_rgb
        return f"#{r:02x}{g:02x}{b:02x}"

# region ANSI escape sequences
    def enter_alternate_buffer() -> None: print("\x1B[?1049h", end="", flush=True)
    def exit_alternate_buffer()  -> None: print("\x1B[?1049l", end="", flush=True)

    def cur_show()         -> None: print("\x1B[?25h", end="", flush=True)
    def cur_hide()         -> None: print("\x1B[?25l", end="", flush=True)

    def cur_home()         -> None: frame.append("\x1B[H" )
    def clear_screen()     -> None: frame.append("\x1B[2J")
    def clear_scrollback() -> None: frame.append("\x1B[3J")

    def fg(
            text: str, 
            r: int | None = None, 
            g: int | None = None, 
            b: int | None = None
    ) -> str:
        r = default_color[0] if r is None else r
        g = default_color[1] if g is None else g
        b = default_color[2] if b is None else b
        return f"\x1B[38;2;{r};{g};{b}m{text}\x1B[39m"

    def bg(
            text: str, 
            r: int | None = None, 
            g: int | None = None, 
            b: int | None = None
    ) -> str:
        r = default_color[0] if r is None else r
        g = default_color[1] if g is None else g
        b = default_color[2] if b is None else b
        return f"\x1B[48;2;{r};{g};{b}m{text}\x1B[49m"
# endregion

    def lighten(
        r: int, g: int, b: int,
        v: int = 5
    ) -> RGB:
        limit = 255 - v
        return (
            r + v if r < limit else 255,
            g + v if g < limit else 255,
            b + v if b < limit else 255,
        )

    def darken(
        r: int, g: int, b: int,
        v: int = 5
    ) -> RGB:
        return (
            r - v if r > v else 0, 
            g - v if g > v else 0, 
            b - v if b > v else 0
        )

    def is_key_pressed(v_key: int) -> bool:
        return bool(user32.GetAsyncKeyState(v_key) & 0x8000)

    def sample_color(x: int, y: int) -> int:
        # Passing None gives you access to the screen rather than a specific window. 
        # A null return value indicates failure.
        hdc = user32.GetDC(None)

        if not hdc:
            raise RuntimeError("Failed to get device context")

        try:
            color = gdi32.GetPixel(hdc, x, y)
            if color == 0xFFFFFFFF or (color & 0xFF000000):
                raise RuntimeError(
                    f"Error capturing pixel: "
                    f"GetPixel failed with return value: {color}"
                )
            return color

        finally:
            user32.ReleaseDC(None, hdc)

    def get_keys() -> Keys:
        return Keys(
            alt   = is_key_pressed(VK_ALT),
            lmb   = is_key_pressed(VK_LMB),
            win   = is_key_pressed(VK_LWIN) or is_key_pressed(VK_RWIN),
            ctrl  = is_key_pressed(VK_CTRL),
            space = is_key_pressed(VK_SPACE)
        )

    def process_keys(keys: Keys) -> None:
        nonlocal ctrl_was_down, lmb_was_down, sampling

        if keys.win and keys.alt:
            if keys.ctrl and not ctrl_was_down:
                sampling = not sampling
            if keys.lmb and not lmb_was_down:
                colors.append(hex_code)

        lmb_was_down = keys.lmb
        ctrl_was_down = keys.ctrl

    def prepare_frame() -> None:
        swatch_top = bg(fg("▗▄▄▄▄▄▄▄▄▖"), 0, 0, 0)
        swatch_middle = (
            fg("▐",   *darkened) +
            bg("        ", *rgb) + 
            fg("▌",   *darkened)
        )
        swatch_bottom = bg(fg("▝▀▀▀▀▀▀▀▀▘"), 0, 0, 0)

        status_text = (
            fg("• Sampling", 33, 163, 66) 
            if sampling 
            else fg("• Stopped", 60, 10, 21)
        )

        frame.append(
            "Color Picker 1.0\n"
            f"Mouse position:\n(x = {pos.x}, y = {pos.y})\n\n"
        )
        
        frame.append(
            f"{swatch_top}\n"
            f"{swatch_middle} RGB: {rgb     }\n"
            f"{swatch_middle} Hex: {hex_code}\n"
            f"{swatch_middle} Dec: {color   }\n"
            f"{swatch_bottom}\n"
            f"{status_text}\n"
        )

        frame.append(
            f"Colors: {colors}"
        )

# endregion

    try:
        enter_alternate_buffer()
        cur_hide()

        while True:
            cur_home()
            clear_screen()
            # clear_scrollback() # Doesn't need in alternate screen buffer

            keys = get_keys()

            # Get mouse positions
            # Pass an object by reference, similar to &obj in C++
            if not user32.GetCursorPos(ctypes.byref(pos)): 
                raise ctypes.WinError(ctypes.get_last_error())

            if sampling:
                color = sample_color(pos.x, pos.y)

            rgb = to_rgb(color)
            hex_code = to_hex(rgb)

            darkened = darken(*rgb)
            default_color = rgb

            process_keys(keys)

            prepare_frame()

            lines = "".join(frame).split("\n")
            
            frame.clear()

            time.sleep(0.01) # 100Hz (Though might be longer due to processing the frame)

    except KeyboardInterrupt:
        pass

    finally:
        exit_alternate_buffer()
        cur_show()

    print("Exiting...")

if __name__ == "__main__":
    main()