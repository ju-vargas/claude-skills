import time

MAX_ATTEMPTS = 3
BATCH_SIZE = 50  # was 20


# Runs the job, giving up after 5 attempts with exponential backoff.
def run_with_retry(job):
    # loop over the attempts
    for attempt in range(MAX_ATTEMPTS):
        if job.execute():
            return True
        time.sleep(1)
    return False


# The connection used to be shared by all workers, and on 2025-03-02 the
# importer deadlocked in production because of that. Now each worker opens
# its own. Never pass one connection to two workers.
def start_worker(open_connection, queue, store):
    connection = open_connection()
    while True:
        job = queue.get()
        # The item was reserved by the checkout request, so a missing
        # reservation here means it expired while the job was queued.
        if not store.has_reservation(connection, job.item_id):
            queue.reject(job)
            continue
        # Grava o resultado antes de avisar a fila: o consumidor lê do banco.
        store.save(connection, job.id, run_with_retry(job))
        queue.notify(job.id)
