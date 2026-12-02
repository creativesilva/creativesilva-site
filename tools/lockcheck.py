#!/usr/bin/env python3
"""Lock this Mac's screen and confirm it, straight from the window server.

Usage:
    python3 tools/lockcheck.py          lock the screen, then confirm
    python3 tools/lockcheck.py --check  only report the current state, lock nothing

Exit codes: 0 locked, 1 still unlocked after 10 seconds, 2 no GUI session to read.

Why this exists: the old `CGSession -suspend` lock tool was removed from recent
macOS, the Control-Command-Q shortcut needs Accessibility permission that a plain
terminal does not have, and `ioreg` does not report the lock flag on these
versions. So this calls CGSessionCopyCurrentDictionary directly, which is the
real answer, and uses the screen saver plus display sleep to do the locking.
Locking only protects the Mac if the password policy is immediate, so this
prints that policy every run.
"""
import ctypes
import subprocess
import sys
import time

CG = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
CF = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")

CF.CFStringCreateWithCString.restype = ctypes.c_void_p
CF.CFStringCreateWithCString.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32]
CF.CFDictionaryGetValue.restype = ctypes.c_void_p
CF.CFDictionaryGetValue.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
CF.CFBooleanGetValue.restype = ctypes.c_bool
CF.CFBooleanGetValue.argtypes = [ctypes.c_void_p]
CF.CFRelease.argtypes = [ctypes.c_void_p]
CG.CGSessionCopyCurrentDictionary.restype = ctypes.c_void_p

UTF8 = 0x08000100


def is_locked():
    """True or False from the real API, or None if there is no GUI session to read."""
    session = CG.CGSessionCopyCurrentDictionary()
    if not session:
        return None
    key = CF.CFStringCreateWithCString(None, b"CGSSessionScreenIsLocked", UTF8)
    try:
        value = CF.CFDictionaryGetValue(session, key)
        return bool(value) and CF.CFBooleanGetValue(value)
    finally:
        CF.CFRelease(key)
        CF.CFRelease(session)


def password_policy():
    """How soon a password is required after the screen locks."""
    result = subprocess.run(
        ["sysadminctl", "-screenLock", "status"],
        capture_output=True,
        text=True,
        check=False,
    )
    for line in (result.stdout + result.stderr).splitlines():
        if "screenLock" in line:
            return line.split("screenLock", 1)[1].strip()
    return "unknown"


def main():
    check_only = "--check" in sys.argv
    print(f"password policy: screenLock {password_policy()}")

    state = is_locked()
    if state is None:
        print("RESULT: cannot read the GUI session from this process")
        return 2

    if check_only:
        print(f"RESULT: {'LOCKED' if state else 'UNLOCKED'}")
        return 0 if state else 1

    if not state:
        print("not locked yet, locking now...")
        subprocess.run(["open", "-a", "ScreenSaverEngine"], check=False)
        subprocess.run(["pmset", "displaysleepnow"], check=False)

    for attempt in range(20):
        if is_locked():
            print(f"RESULT: LOCKED (confirmed after {attempt * 0.5:.1f}s)")
            return 0
        time.sleep(0.5)

    print("RESULT: STILL UNLOCKED after 10s")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
