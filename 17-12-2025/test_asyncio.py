import pytest
import asyncio
import time
from asyncIO import sleep_async, sleep_sync

def test_sleep_async():
    start_time = time.perf_counter()
    sleep_sync("TestSync", 1)
    end_time = time.perf_counter()

    assert end_time - start_time >= 5

@pytest.mark.asyncio
async def test_run_async_efficiency():
    start_time = time.perf_counter()
    
    await asyncio.gather(
        sleep_async("A", 1),
        sleep_async("B", 1),
        sleep_async("C", 1)
    )
    
    end_time = time.perf_counter()
    total_time = end_time - start_time
    

    assert total_time < 2