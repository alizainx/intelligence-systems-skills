# Concept demo: structured concurrency -- a failing child cancels its siblings.
import asyncio
async def main():
    cancelled = []
    async def ok():
        try: await asyncio.sleep(5)
        except asyncio.CancelledError: cancelled.append(1); raise
    async def bad(): await asyncio.sleep(0.01); raise RuntimeError("boom")
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(ok()); tg.create_task(bad())
    except* RuntimeError: pass
    assert cancelled == [1]
asyncio.run(main())
print("OK")
