import pytest
from gio_mon import Basket

def test_basket_rong_co_suc_chua_toi_thieu_mot_o():
    basket = Basket()

    assert len(basket) == 0
    assert basket.items() == []
    assert basket._capacity == 1

def test_pop_mac_dinh_xoa_mon_cuoi_va_giam_kich_thuoc():
    basket = Basket(["Phở", "Trà đá", "Bánh mì"])

    assert basket.pop() == "Bánh mì"
    assert basket.items() == ["Phở", "Trà đá"]
    assert len(basket) == 2
    assert basket._data[2] is None
    assert basket.moves == 0

def test_pop_o_dau_dich_cac_mon_con_lai():
    basket = Basket(["A", "B", "C"])

    assert basket.pop(0) == "A"
    assert basket.items() == ["B", "C"]
    assert len(basket) == 2
    assert basket._data == ["B", "C", None]
    assert basket.moves == 2

def test_pop_chap_nhan_chi_so_am():
    basket = Basket(["A", "B", "C"])

    assert basket.pop(-2) == "B"
    assert basket.items() == ["A", "C"]

def test_pop_bao_loi_khi_chi_so_qua_lon():
    basket = Basket(["A", "B", "C"])

    with pytest.raises(IndexError):
        basket.pop(3)

    assert basket.items() == ["A", "B", "C"]

def test_pop_bao_loi_khi_chi_so_am_qua_lon():
    basket = Basket(["A", "B", "C"])

    with pytest.raises(IndexError):
        basket.pop(-4)

    assert basket.items() == ["A", "B", "C"]

def test_pop_gio_rong_bao_index_error():
    basket = Basket()

    with pytest.raises(IndexError):
        basket.pop()

    assert basket.items() == []

def test_remove_chi_xoa_lan_xuat_hien_dau_tien():
    basket = Basket(["Trà đá", "Trà đá", "Bánh mì"])
    basket.remove("Trà đá")

    assert basket.items() == ["Trà đá", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 1
    assert basket.moves == 2

def test_remove_mon_cuoi_tinh_so_lan_kiem_tra():
    basket = Basket(["A", "B", "C"])
    basket.remove("C")

    assert basket.items() == ["A", "B"]
    assert basket.checks == 3
    assert basket.moves == 0

def test_remove_mon_khong_co_bao_value_error_va_giu_nguyen_gio():
    basket = Basket(["Phở", "Bánh mì"])

    with pytest.raises(ValueError, match="không tìm thấy món"):
        basket.remove("Cơm tấm")

    assert basket.items() == ["Phở", "Bánh mì"]
    assert len(basket) == 2
    assert basket.checks == 2
