def honk_horn(times=1):
    max_honks = 10

    if not 1 <= times <= max_honks:
        raise ValueError("Times must be between 1 and 10")

    return "Honk! " * times
