from dojo_helper import part  # also puts work/ on the import path

from practice import member_ids, read_chunks


def test_member_ids():
    assert member_ids(["call m12", "no id", "sms m7"]) == [12, 7]


def test_read_chunks_stops_at_the_first_empty_chunk():
    assert read_chunks(["a", "b", "", "c"]) == ["A", "B"]
    assert read_chunks([]) == []
