import queue

def test_queue() -> None:
    q = queue.Queue()
    q.put(1)
    q.put(2)
    q.put(3)
    print(q.get())
    print(q.get_nowait())
    print(q.get())

def test_queue_with_timeout() -> None:
    q = queue.Queue()
    q.put(1)
    q.put(2)
    q.put(3)
    print(q.get(timeout=1))
    print(q.get_nowait())
    print(q.get(timeout=1))

def test_queue_with_block() -> None:
    q = queue.Queue()
    q.put(1)
    q.put(2)
    q.put(3)
    print(q.get())
    print(q.get(block=False))
    print(q.get())

def main() -> None:
    # test_queue()
    # test_queue_with_timeout()
    test_queue_with_block()

if __name__ == "__main__":
    main()