def mass_difference(mass_a, mass_b):
    """Return the difference in grams between two body masses (mass_a - mass_b)."""
    return mass_a - mass_b


def largest_gap_between(masses):
    """Return the gap in grams between the largest and smallest mass in a list.
    """
    if len(masses) == 0:
        return None
    return max(masses) - min(masses)
