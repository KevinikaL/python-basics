r = 255
g = 165
b = 0
print(f"rgb({r}, {g}, {b})")

name = "orange"
print(f"{name} is rgb({r}, {g}, {b})")

total = r + g + b
print(total)

if total > 600:
    print("light")
elif total > 300:
    print("medium")
else:
    print("dark")


def brightness(r, g, b):
    """Return the three channels added together."""
    return r + g + b


print(brightness(255, 165, 0))

def to_css(r, g, b):
    """Return the color as a CSS rgb string."""
    return f"rgb({r}, {g}, {b})"

print(to_css(255, 165, 0))
print(to_css(0, 128, 128))

def describe(r, g, b):
    """Return the brightness description of a color."""
    total = brightness(r, g, b)

    if total > 600:
        return "light"
    elif total > 300:
        return "medium"
    else:
        return "dark"

print(describe(255, 255, 255))
print(describe(255, 165, 0))
print(describe(0, 0, 128))

def describe_point(x, y):
    """Return the location of a point using two numbers."""
    if x == 0 and y == 0:
       return "origin"   
    elif x == 0 or y == 0:
       return "on an axis"
    else:
        return "in a quadrant"

print(describe_point(0, 0))
print(describe_point(0, 5))
print(describe_point(3, 0))
print(describe_point(3, 4))  

def to_hex(r, g, b):
    """Return the color as a hexadecimal string."""
    return f"#{r:02x}{g:02x}{b:02x}"

print(to_hex(255, 165, 0))
print(to_hex(0, 128, 128))
print(to_hex(255, 255, 255))

# I thought Copilot would suggest testing negative numbers,
# but it mentioned decimals instead. I made my docstring
# clearer and kept the rest of my code because there were no bugs.