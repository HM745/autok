def bekeres():
    auto = input("Autó neve?")
    gyartas = int(input("Gyártási dátum?"))
    print("I/A")
    print(f"\tAutó neve:{auto}")
    print(f"\tGyártási dátum:{gyartas}")
    if gyartas == 2026:
        print("I/B")
        print(f"\tEz a {auto} egy friss gyártás")
    elif gyartas < 2000:
        print("I/B")
        print(f"\tEz a {auto} egy öreg gyártás")
    else:
        print("I/B")
        print(f"\tEz a {auto} átlagos korú")