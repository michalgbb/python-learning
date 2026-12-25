import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    con = {"1": "13", "2": "14", "3": "15", "4": "16", "5": "17", "6": "18", "7": "19", "8": "20",
           "9": "21", "10": "22", "11": "23"}
    
    matches = re.search(r"^(\d+)(?::(\d{2}))? (AM|PM) to (\d+)(?::(\d{2}))? (PM|AM)+$", s)
    
    if matches:    
        # sprawdzenie godzin i minut
        for h in (matches.group(1), matches.group(4)):
            if not 1 <= int(h) <= 12:
                raise ValueError
        for m in (matches.group(2), matches.group(5)):
            if m is not None and not 0 <= int(m) <= 59:
                raise ValueError

        if matches.group(3) == "PM":
            hour = matches.group(1)
            if hour in con:
                from_hour = con[hour]
            else:
                from_hour = hour
        elif matches.group(3) == "AM" and matches.group(1) == "12":
            from_hour = "00"
        else:
            from_hour = matches.group(1)
            
        if matches.group(6) == "PM":
            hour2 = matches.group(4)
            if hour2 in con:
                to_hour = con[hour2]
            else:
                to_hour = hour2
        elif matches.group(6) == "AM" and matches.group(4) == "12":
            to_hour = "00"
        else:
            to_hour = matches.group(4)

        from_minute = matches.group(2) or "00"
        to_minute = matches.group(5) or "00"

    else:
        raise ValueError

    return f"{int(from_hour):02}:{from_minute} to {int(to_hour):02}:{to_minute}"
    

if __name__ == "__main__":
    main()