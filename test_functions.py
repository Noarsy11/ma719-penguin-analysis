import pytest
from functions import mass_difference, largest_gap_between


def test_mass_difference_positive():
    assert mass_difference(4000, 3500) == 500
def test_mass_difference_equal_masses_is_zero():
    assert mass_difference(3600, 3600) == 0
def test_largest_gap_normal_list():
    assert largest_gap_between([3600, 3800, 4600]) == 1000
def test_largest_gap_single_value_is_zero():
    assert largest_gap_between([3700]) == 0
