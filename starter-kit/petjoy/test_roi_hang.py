"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PJ-1", "PJ-2", "PJ-3"]:
        q.enqueue(ma)
    assert q.roi_hang("PJ-3") is True
    q.enqueue("PJ-4")
    assert q.to_list() == ["PJ-1", "PJ-2", "PJ-4"]
    assert q.size() == 3


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()
    q.enqueue("PJ-1")
    q.enqueue("PJ-2")
    assert q.roi_hang("PJ-1") is True
    assert q.peek() == "PJ-2"
    assert q.dequeue() == "PJ-2"
    assert q.is_empty()
