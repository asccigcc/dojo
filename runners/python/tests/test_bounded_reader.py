import os

from dojo_runner.bounded_reader import BoundedReader


def test_keeps_the_first_bytes_and_counts_the_rest():
    read_fd, write_fd = os.pipe()
    reader = BoundedReader(os.fdopen(read_fd, "rb"), 10).start()
    os.write(write_fd, b"a" * 25)
    os.close(write_fd)
    assert reader.value() == "a" * 10 + "\n...[output truncated: 15 more bytes]"
