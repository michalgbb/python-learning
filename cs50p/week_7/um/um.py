import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):

    matches = re.findall(r"\bum\b", s, re.IGNORECASE)
    count = len(matches)
    # if matches:
    #     for i in range(len(matches)):
    #         count = i + 1
    
    return count

if __name__ == "__main__":
    main()