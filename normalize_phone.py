import re

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]
num = "067\\t123 4567"
def normalize_phone(num):
    pattern = r"[A-Z\sa-z\\*()-]+"
    num = re.sub(pattern, '', num)
    check = num[:3]
    match check:
        case "380":
            num = (f"+{num}")
        case "+38":
            pass
        case _:
            check = num[:1]
            if  check == "0":
                num = (f"+38{num}")
            else:
                num = (f"+380{num}")
    return num
    
sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
