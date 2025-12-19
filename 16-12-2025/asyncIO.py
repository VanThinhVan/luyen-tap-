import time
import asyncio

def sleep_sync(name, duration):
    print(f"Sync task: {name}: Bat dau nuong(doi {duration}s)" )
    time.sleep(duration)
    print(f"Syntask {name} xong")

def run_sleep_sync():
    print("BAT DAU CHAY DONG BO SYNC")
    start_time=time.perf_counter()
    
    sleep_sync("A",2)
    sleep_sync("B",2)
    sleep_sync("C",2)
    
    end_time=time.perf_counter()
    print(f"Tong thoi gian Sync: {end_time - start_time:.2f} giay")


async def sleep_async(name, duration):
    print(f"🚀 Async Task {name}: Bắt đầu nướng (đợi {duration}s)...")
    await asyncio.sleep(duration)
    print(f"Async task {name}:Xong!")

async def run_async_demo():
      print("BAT DAU CHAY ASYNC:")
      start_time= time.perf_counter()
      
      await asyncio.gather(
          sleep_async("A",2),
          sleep_async("B",2),
          sleep_async("C",2)
      )
      end_time = time.perf_counter()
      print(f"⚡ Tổng thời gian Async: {end_time - start_time:.2f} giây")
if __name__ == "__main__":
   
    asyncio.run(run_async_demo())

