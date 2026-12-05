from farming import Farming

def test_day2():
    f = Farming()
    assert f.dist_stops("roygbv") == 11
    assert f.dist_stops("vbgyor") == 30

def test_fail():
    assert True