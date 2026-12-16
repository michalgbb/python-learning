from plates import is_valid

def test_valid():
    
    assert is_valid("SB0") == False
    assert is_valid("SB123") == True
    assert is_valid("SB10000000") == False
    assert is_valid("S2") == False
    assert is_valid("SB103") == True
    assert is_valid("SB1.34") == False
    assert is_valid("KR1P1") == False

