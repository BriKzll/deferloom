"""Basic usage: fire-and-forget plus blocking result."""
import time

from deferloom import defer, Scheduler


@defer(retries=3)
def fetch_and_cache(url: str) -> dict:
    # pretend this is a slow HTTP call
    time.sleep(1)
    return {"url": url, "status": 200}


@defer(queue="emails")
def send_welcome(user_id: int) -> None:
    print(f"would email user {user_id}")


def main():
    sched = Scheduler()
    sched.start()

    handle = fetch_and_cache.delay(args=("https://example.com",))
    print("scheduled", handle.id)

    send_welcome.delay(kwargs={"user_id": 7})

    result = handle.result_value(timeout=30)
    print("result:", result)

    sched.stop()


if __name__ == "__main__":
    main()
