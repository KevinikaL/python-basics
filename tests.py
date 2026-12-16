# Keep a number between 0 and 255
def clamp(n):
    """Return n kept between 0 and 255."""

    # If the number is below 0, return 0
    if n < 0:
        return 0
    # If the number is above 255, return 255
    elif n > 255:
        return 255
    # Otherwise, return the original number
    else:
        return n

# Create the opposite of a color
def invert(color):
    """Return the opposite color."""

    # Create an empty list to store the new values
    inverted = []
    # Go through each RGB number in the color
    for channel in color:

        # Subtract each number from 255
        inverted.append(255 - channel)
    # Return the new list of RGB values
    return inverted


# Create a temporary function for darkening colors
def darken(color, amount):
    """Return the color with amount taken from every channel."""

    # Create an empty list to store the new values f
    darkened = []
    # Go through each RGB number in the color
    for channel in color:
        # Subtract the amount from each channel
        darkened.append(clamp(channel - amount))
    # Return the new list of RGB values
    return darkened

# TESTS FOR CLAMP

# Check a number above 255
assert clamp(300) == 255

# Check a number below 0
assert clamp(-40) == 0

# Check a number already within range
assert clamp(128) == 128


# TEST FOR INVERT

# Check that each RGB number is subtracted from 255
assert invert([255, 127, 80]) == [0, 128, 175]


# TESTS FOR DARKEN

# Check that 50 is subtracted from each channel
assert darken([200, 100, 50], 50) == [150, 50, 0]

# Check that darkening white by 55 returns gray
assert darken([255, 255, 255], 55) == [200, 200, 200]


# This message only prints if every test passes
print("All tests passed.")