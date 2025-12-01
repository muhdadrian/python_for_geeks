import pandas
def print_dataframe(dict):
    """This function output a dictionary as a data frame"""
    brics = pandas.DateFrame(dict)
    print(brics)