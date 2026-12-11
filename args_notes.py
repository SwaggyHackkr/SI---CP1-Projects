#SI, Period 1, Args notes.

#args is when we use it when we are unsure how many arguements we are using
#args positional arguements when we know when they are lined up with a parameter
#kwargs make dicitonaries, when we run it we can accses pieces of information to gather a part of a dictionary
#keyword args come last



def hello(*args):
    print(args)
    for name in args:
        print(f"Hello{name}!")

hello("Pedro", "Taiwo", "Pedrito", "Compadre")

hello("Miss", "bakare")


def clean(**kwargs):
    if kwargs.get("type") == "str":
        return kwargs["data"].strip().lower()
    elif kwargs["type"] == "int":
        return int("data")
    elif kwargs["type"] == "float":
        return round(float(kwargs["data"]),kwargs["decimals"])
    elif kwargs["type"] == "list":
        return str(f"{x}), " for x in kwargs["data"])
    elif kwargs["type"] == "bool":
        return f"{kwargs['data']}"
    
print(clean(type="float", data="3.1415", decimals=3))
print(clean(data="utah", type="str"))

