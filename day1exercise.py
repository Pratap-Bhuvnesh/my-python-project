from datetime import date


date1 = date.today()
date2 = date(1989,1,8)
print("current year is ", date2.year)
print("My age is ",(date1.year-date2.year) )