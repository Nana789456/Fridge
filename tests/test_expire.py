from datetime import date, timedelta
from decimal import Decimal

import pytest


from tests.tools import fridge_with_goods


def test_expire_good_exist(fridge_with_goods):

    goods = fridge_with_goods.expire(4)
    
    assert goods == [('яйца', Decimal('10'))]


def test_expire_no_good(fridge_with_goods):

    goods = fridge_with_goods.expire(-55555)
    
    assert goods == []
