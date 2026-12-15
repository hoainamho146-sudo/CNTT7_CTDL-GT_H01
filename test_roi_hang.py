"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PS-111", "PS-222", "PS-333"]:
        q.enqueue(ma)

    ket_qua = q.roi_hang("PS-333")

    assert ket_qua is True
    assert q.to_list() == ["PS-111", "PS-222"]
    assert q.size() == 2
    assert q.head is not None and q.head.value == "PS-111"
    assert q.tail is not None and q.tail.value == "PS-222"

    # Kiểm tra tail vẫn trỏ đúng sau khi thêm xe mới
    q.enqueue("PS-444")
    assert q.to_list() == ["PS-111", "PS-222", "PS-444"]
    assert q.tail.value == "PS-444"
    assert q.size() == 3


def test_roi_o_to_dau_hang():
    # Trường hợp hàng có nhiều phần tử, xe đầu rời hàng
    q = LinkedQueue()
    for ma in ["PS-111", "PS-222", "PS-333"]:
        q.enqueue(ma)

    assert q.roi_hang("PS-111") is True
    assert q.to_list() == ["PS-222", "PS-333"]
    assert q.size() == 2
    assert q.head is not None and q.head.value == "PS-222"
    assert q.tail is not None and q.tail.value == "PS-333"

    # Trường hợp hàng chỉ có đúng 1 phần tử ở đầu hàng
    q_mot = LinkedQueue()
    q_mot.enqueue("PS-999")
    assert q_mot.roi_hang("PS-999") is True
    assert q_mot.to_list() == []
    assert q_mot.size() == 0
    assert q_mot.head is None
    assert q_mot.tail is None
