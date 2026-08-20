from wireless_test import check_wireless_kpi

def test_good_radio_condition():
    throught = 150
    bler = 0.05

    assert check_wireless_kpi(throught, bler) is True

def test_bad_throughput():
    throught = 80
    bler = 0.05

    assert check_wireless_kpi(throught, bler) is False

def test_bad_bler():
    throught = 150
    bler = 0.20

    assert check_wireless_kpi(throught, bler) is False