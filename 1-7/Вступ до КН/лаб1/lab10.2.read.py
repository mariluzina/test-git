import shelve

with shelve.open('elements17.dat', "r") as db:
    print("Елементи з порядковими номерами від 1 до 10:")
    for key in db:
        if db[key] >= 1 and db[key] <= 10:
            print(key, db[key])