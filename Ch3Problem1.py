month = int(input('Enter the month (1-12)'))
day = int(input('Enter the day (1-31)'))
year = int(input('Enter the last two digits of the year (60 for 1960)'))

if day * month == year:
    print(f"The Date: {month}/{day}/{year} is magic!")
else:
    print(f"The Date: {month}/{day}/{year} is not magic!")
