from twttr import shorten

def test_shorten():
    assert shorten("Twitter") == "Twttr"
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("123") == "123"
    assert shorten("TWITTER") == "TWTTR"
    
    
def test_empty():
    assert shorten("") == ""
    assert shorten(" ") == " "