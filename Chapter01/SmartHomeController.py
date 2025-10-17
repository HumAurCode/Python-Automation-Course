device=input("Enter Device = ")

match device:
    case "fan":
        print("Turn ON Fan")
    case "light":
        print("Turn ON lights")
    case "ac":
        print("Starting AC")
    case _:
        print("Device not recognize")            