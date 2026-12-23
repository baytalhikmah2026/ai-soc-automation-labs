"""The hatch passes everything on unchanged, and doesn't mind a sleeping desk."""

import asyncio

from hatch import opening


async def talk(desk_awake: bool) -> bytes:
    async def desk(reader, writer):
        writer.write((await reader.read(100)).upper())
        writer.close()

    inside = await asyncio.start_server(desk, "127.0.0.1", 0)
    port = inside.sockets[0].getsockname()[1]
    if not desk_awake:
        inside.close()
        await inside.wait_closed()
    hatch = await asyncio.start_server(opening("127.0.0.1", port), "127.0.0.1", 0)
    reader, writer = await asyncio.open_connection("127.0.0.1", hatch.sockets[0].getsockname()[1])
    writer.write(b"an alert")
    answer = await asyncio.wait_for(reader.read(100), 5)
    writer.close()
    return answer


def test_what_goes_in_comes_out_again():
    assert asyncio.run(talk(desk_awake=True)) == b"AN ALERT"


def test_a_sleeping_desk_gives_a_short_silence_and_no_crash():
    assert asyncio.run(talk(desk_awake=False)) == b""
