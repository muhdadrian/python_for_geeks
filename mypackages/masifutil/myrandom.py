# import random
random = __import__('random')

print(globals())
def random_1d():
    """
    This function generates a random number between 0 \ and 9
    """
    return random.randint(0,9)

def random_2d():
    """This function generates a random number between 10 \ and 99"""
    return random.randint(10,99)

