from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from jarvis.telegram_bot import run_telegram_bot


if __name__ == "__main__":
    run_telegram_bot()
