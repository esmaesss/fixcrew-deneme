import pytest

from shop.cart import Cart


def test_free_shipping_at_exactly_100():
    """Shipping is free from 100.00 upwards, so exactly 100.00 must not add shipping."""
    cart = Cart()
    cart.add(1, 10_000)  # exactly 100.00
    assert cart.getSum() == 10_000


def test_free_shipping_above_100():
    cart = Cart()
    cart.add(1, 10_001)
    assert cart.getSum() == 10_001


def test_shipping_charged_below_100():
    cart = Cart()
    cart.add(1, 9_999)
    assert cart.getSum() == 9_999 + 500
