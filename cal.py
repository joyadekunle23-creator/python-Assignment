import calendar

def calender():
    print("WELCOME TO THE CALENDER APP")
    try:
        year = int(input("Enter the year: "))
        month = int(input("Enter the month (1-12): "))
        if month < 1 or month > 12:
            print("Error: Month must be between 1 and 12.")
            return
        cal = calendar.TextCalendar(calendar.SUNDAY)
        print(cal.formatmonth(year, month))
    except ValueError:
        print("Error: Please enter valid integers for year and month.")

calender()