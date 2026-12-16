def clamp(n):
    """Return n kept between 0 and 255."""
    if n < 0:
        return 0
    elif n > 255:
        return 255
    else:
        return n


# Check that numbers above 255 return 255
assert clamp(300) == 255

print("All tests passed.")