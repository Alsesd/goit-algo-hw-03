import datetime

date = ""

def get_days_from_today(date: str): 
    try: 
        usrdate = datetime.datetime.strptime(date, "%Y-%m-%d")
    except: 
        ValueError
        return "Invalid time format"      
    nowdate = datetime.datetime.now()
    deldate = nowdate.toordinal() - usrdate.toordinal()
    return deldate

print(get_days_from_today(date))
