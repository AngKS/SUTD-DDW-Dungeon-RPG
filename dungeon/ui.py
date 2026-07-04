"""Cross-platform terminal helpers. Standard library only. No participant TODOs here.

Design goals:
  * Works on macOS / Linux / Windows terminals.
  * ASCII-only output (ANSI colour is optional and auto-disabled when not supported or
    when the game is driven by a script, e.g. the demo / the tests).
  * All user input goes through `ask()` / `prompt()` so the demo can feed a script.
"""
from __future__ import annotations

import os
import sys
import time
from typing import Iterable, Optional

# --- colour ---------------------------------------------------------------------------

_USE_COLOUR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None

_CODES = {
    "reset": "\033[0m", "bold": "\033[1m", "dim": "\033[2m",
    "red": "\033[31m", "green": "\033[32m", "yellow": "\033[33m",
    "blue": "\033[34m", "magenta": "\033[35m", "cyan": "\033[36m",
    "white": "\033[37m", "grey": "\033[90m",
}


def colour(text: str, name: str) -> str:
    """Wrap `text` in an ANSI colour if colour output is enabled, else return it plain."""
    if not _USE_COLOUR:
        return text
    return f"{_CODES.get(name, '')}{text}{_CODES['reset']}"


def set_colour_enabled(enabled: bool) -> None:
    global _USE_COLOUR
    _USE_COLOUR = enabled


# --- output ---------------------------------------------------------------------------

# When True (tests), typewriter effects are skipped so output is instant/deterministic.
FAST = False
# When True (demo/attract mode), input comes from a script and pauses auto-advance.
AUTO = False
AUTO_DELAY = 0.7


def clear() -> None:
    """Clear the screen (no-op when output is not a terminal)."""
    if not sys.stdout.isatty():
        print("\n" * 2)
        return
    os.system("cls" if os.name == "nt" else "clear")


def slow(text: str = "", delay: float = 0.018, end: str = "\n") -> None:
    """Typewriter-print. Instant when FAST is set (demo/tests)."""
    if FAST or not sys.stdout.isatty():
        print(text, end=end)
        return
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()


def line(text: str = "") -> None:
    print(text)


def rule(width: int = 62, ch: str = "=") -> None:
    print(colour(ch * width, "grey"))


def banner(title: str, width: int = 62) -> None:
    rule(width)
    pad = max(0, (width - len(title)) // 2)
    print(colour(" " * pad + title, "bold"))
    rule(width)


def box(lines: Iterable[str], width: int = 62, title: str = "") -> None:
    """Draw an ASCII box around `lines`."""
    lines = list(lines)
    inner = width - 2
    top = "+" + (f" {title} ".center(inner, "-") if title else "-" * inner) + "+"
    print(top)
    for ln in lines:
        print("|" + ln[:inner].ljust(inner) + "|")
    print("+" + "-" * inner + "+")


def pause(msg: str = "Press Enter to continue...") -> None:
    if AUTO:
        time.sleep(AUTO_DELAY)
        return
    if FAST or not sys.stdin.isatty():
        return
    try:
        input(colour(msg, "grey"))
    except (EOFError, KeyboardInterrupt):
        pass


# --- input ----------------------------------------------------------------------------

# A queue of scripted inputs (used by demo mode). When non-empty, `ask` pops from it.
_scripted: list[str] = []


def feed_script(inputs: Iterable[str]) -> None:
    """Queue scripted inputs for `ask()` to consume (demo mode)."""
    _scripted.extend(inputs)


def ask(prompt_text: str = "> ") -> str:
    """Read one line of input. Consumes a scripted input first if any are queued."""
    if _scripted:
        value = _scripted.pop(0)
        print(colour(prompt_text, "cyan") + value)
        if AUTO:
            time.sleep(AUTO_DELAY)
        return value
    if AUTO:
        # Demo script exhausted -- end gracefully instead of blocking for input.
        return "q"
    try:
        return input(colour(prompt_text, "cyan"))
    except (EOFError, KeyboardInterrupt):
        return "q"


def ask_choice(prompt_text: str, options: list[str], default: Optional[str] = None) -> str:
    """Ask until the user picks one of `options` (case-insensitive). Returns the option."""
    lowered = {o.lower(): o for o in options}
    while True:
        raw = ask(prompt_text).strip().lower()
        if raw == "" and default is not None:
            return default
        if raw in lowered:
            return lowered[raw]
        # allow unique-prefix matches, e.g. "at" -> "attack"
        matches = [o for k, o in lowered.items() if k.startswith(raw)] if raw else []
        if len(matches) == 1:
            return matches[0]
        print(colour(f"  (choose one of: {', '.join(options)})", "yellow"))
