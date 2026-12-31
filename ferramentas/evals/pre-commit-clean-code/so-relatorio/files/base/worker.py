import time


def run(queue):
    while True:
        job = queue.get()
        job.execute()
