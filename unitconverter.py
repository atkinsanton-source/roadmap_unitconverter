

def convert_length (value, from_unit, to_unit):
    conversions = {
        "km" : 1000
        "m" : 1
        "dm" : 0.1
        "cm" : 0.01
        "mm" : 0.001
        "foot": 0,3048
        "inch" : 0,2054
    }

    for unit in conversions:
        if unit == from_unit:
            interimcalc = value/from_unit
        break


