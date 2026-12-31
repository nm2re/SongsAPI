# carries data of the albums

from dataclasses import dataclass
from pathlib import Path
from typing import Callable
import asyncio

@dataclass # write without self for init
class JobContext:
    album: dict
    log: Callable[[str], None]
    overwrite: bool = False
    rename_to: dict |  None = None
    folder: Path | None = None
    process: asyncio.subprocess.Process | None = None