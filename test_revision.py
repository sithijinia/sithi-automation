import pytest


# 🍽️ FIXTURE: yield-এর আগে setup, পরে teardown
@pytest.fixture
def basket():
    print("\n🧺 setup: basket ready")
    items = ["apple", "banana"]
    yield items
    print("\n🧹 teardown: basket cleaned")


# টেস্ট fixture পায় শুধু বন্ধনীতে নামটা লিখে
def test_basket_has_two(basket):
    assert len(basket) == 2


# 🫙 smoke স্টিকার লাগানো টেস্ট
@pytest.mark.smoke
def test_basket_has_apple(basket):
    assert "apple" in basket


# 📠 PARAMETRIZE: ৩টা ডেটা = ৩টা টেস্ট
@pytest.mark.parametrize("username", [
    "standard_user",
    "problem_user",
    "performance_glitch_user",
])
def test_username_has_user(username):
    assert "user" in username


# ❌ নাম test_ দিয়ে শুরু হয়নি, তাই pytest এটাকে টেস্ট মনে করবে না
def helper_not_a_test():
    assert 1 == 2