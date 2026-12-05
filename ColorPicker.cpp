#include <windows.h>

COLORREF GetPixelColorAtCursor() {
    POINT p;
    GetCursorPos(&p);
}