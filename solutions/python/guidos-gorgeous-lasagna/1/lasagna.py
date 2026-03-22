"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40 #in minutes
PREPARATION_TIME = 2 #in minutes

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Returns the preparation time in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna.
    :return: int - preparation time (in minutes) total for all layers while one layer is done in 'PREPARATION_TIME' minutes.

    Function that returns the total preparation time based on the number of layers.
    """

    return PREPARATION_TIME * number_of_layers


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Returns the total elapsed time time in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna, will help with total prep time
    :param elapsed_bake_time: int - the number of minutes the lasagna has spent baking in the oven already
    :return: int - total elapsed time (in minutes) which covers prepping and baking altogether.

    Function that returns the current elapsed time in minutes.
    """
    
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
