import worker


class FlakyJob:
    def __init__(self, failures):
        self.failures = failures

    def execute(self):
        self.failures -= 1
        return self.failures < 0


# FAILS until run_with_retry stops giving up on the first error (#58).
def test_retries_after_a_failure(monkeypatch):
    monkeypatch.setattr(worker.time, "sleep", lambda seconds: None)
    # the job fails twice and then works
    assert worker.run_with_retry(FlakyJob(failures=2))


def test_gives_up_after_the_last_attempt(monkeypatch):
    monkeypatch.setattr(worker.time, "sleep", lambda seconds: None)
    assert not worker.run_with_retry(FlakyJob(failures=worker.MAX_ATTEMPTS))
