"""The hatch in the outer wall: hands bytes in and out, and never looks at them.

Usage: python hatch.py n8n:5678 thehive:9000     one opening for each desk, with the same number
"""

import asyncio
import sys


async def pass_on(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except ConnectionError:
        pass    # somebody hung up
    finally:
        writer.close()


def opening(host: str, port: int):
    async def visit(reader, writer):
        try:
            inside = await asyncio.open_connection(host, port)
        except OSError:    # the desk is asleep, so close the hatch again
            writer.close()
            return
        await asyncio.gather(pass_on(reader, inside[1]), pass_on(inside[0], writer))
    return visit


async def main(desks: list[str]) -> None:
    for desk in desks:
        host, port = desk.split(":")
        await asyncio.start_server(opening(host, int(port)), "0.0.0.0", int(port))
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
