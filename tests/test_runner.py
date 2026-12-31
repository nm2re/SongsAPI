
import asyncio
import sys

from services.context import JobContext
from services.runner import run_streaming

CHILD = r'''
import sys
print("one", flush=True)
print("two", file=sys.stderr, flush=True)
print("\x1b[32mgreen\x1b[0m", flush=True)
sys.exit(3)
'''


async def main():
    ctx = JobContext(album={}, log=print)
    code = await run_streaming([sys.executable, "-c", CHILD], ctx)
    print("exit code:", code)
    print("process cleared:", ctx.process is None)


asyncio.run(main())
