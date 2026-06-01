# import asyncio

# sem = asyncio.Semaphore(2) # Limit the number of concurrent workers to 2. Resource management.
# async def worker(name, delay):
#     async with sem:
#         print(f"{name} is working")
#         await asyncio.sleep(delay)
#         print(f"{name} is done")
        
# async def main():
#     await asyncio.gather(worker("A", 3), worker("B", 1), worker("C", 1), worker("D", 2))
    
# asyncio.run(main())

import tempfile
import os
fd, path = tempfile.mkstemp(suffix=".py")

with open(path, "w") as f:
    f.write("print('Hello, World!')")
    os.close(fd)  # Close the file descriptor after writing
os.write(fd, b"print('Hello, World2!')")  # This will write the content to the file
print(open(path).read())  # This will read the content of the file, which is "print('Hello, World!')"
    
os.unlink(path)