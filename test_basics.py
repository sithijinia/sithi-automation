def test_addition():
    assert 2 + 3 == 5

def test_upper():
    name = "Sithi"
    assert name.upper() == "SITHI"

def test_list_length():
    users = ["standard_user", "locked_out_user"]
    assert len(users) == 2

def test_wrong_on_purpose():
    assert 10 / 2 == 5