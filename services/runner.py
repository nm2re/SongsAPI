import asyncio
import os
import re

from .context import JobContext

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


async def run_streaming(cmd: list[str], ctx: JobContext, skip_prefixes=("[download",)):

    p = await asyncio.create_subprocess_exec(*cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT, env={**os.environ, "PYTHONENCODING": "utf-8"}) # *cmd to unpack the full arg into their own separate args

    ctx.process = p


    try:
        async for raw in p.stdout:
            line = ANSI_RE.sub("", raw.decode("utf-8", errors="replace")).rstrip()

            if line and not line.startswith(skip_prefixes):
                ctx.log(line)

        return await p.wait()

    finally:
        if p.returncode is None:
            p.kill()
        ctx.process = None
