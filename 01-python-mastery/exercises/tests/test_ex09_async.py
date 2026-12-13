import asyncio

import pytest

from pykata._loader import load_exercise

m = load_exercise("ex09_async")


def test_gather_with_limit_respects_limit_and_order():
    running = 0
    peak = 0

    def make(i):
        async def work():
            nonlocal running, peak
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.01 * (5 - i % 5))
            running -= 1
            return i * i

        return work

    results = asyncio.run(m.gather_with_limit([make(i) for i in range(10)], limit=3))
    assert results == [i * i for i in range(10)]
    assert peak <= 3


def test_gather_is_actually_concurrent():
    async def slow():
        await asyncio.sleep(0.1)
        return 1

    async def main():
        loop = asyncio.get_running_loop()
        start = loop.time()
        await m.gather_with_limit([slow] * 5, limit=5)
        return loop.time() - start

    assert asyncio.run(main()) < 0.3


def test_fetch_all_handles_timeouts_and_errors():
    async def fake_fetch(url):
        if url == "slow":
            await asyncio.sleep(1)
        if url == "bad":
            raise ConnectionError("down")
        return f"<html>{url}</html>"

    result = asyncio.run(m.fetch_all(fake_fetch, ["a", "slow", "bad", "b"], limit=2, timeout=0.05))
    assert result["a"] == "<html>a</html>"
    assert result["b"] == "<html>b</html>"
    assert result["slow"] == "ERROR: TimeoutError"
    assert result["bad"] == "ERROR: ConnectionError"


def test_first_success():
    async def fail_fast():
        await asyncio.sleep(0.01)
        raise RuntimeError("provider A down")

    async def ok_medium():
        await asyncio.sleep(0.05)
        return "B"

    async def ok_slow():
        await asyncio.sleep(0.5)
        return "C"

    assert asyncio.run(m.first_success([fail_fast, ok_medium, ok_slow])) == "B"


def test_first_success_all_fail():
    async def boom():
        raise ValueError("x")

    with pytest.raises(ValueError):
        asyncio.run(m.first_success([boom, boom]))
