#At one college, the tuition for a full-time student is $8,000 per semester.
#It has been announced that the tuition will increase by 3 percent each year for the next 5 years.
#Write a program with a loop that displays the projected semester tuition amount for the next 5 years.

tuition = 8000.00
aRate = 0.03

print(f"It has been announced that the tuition will increase by 3 percent each year for the next 5 years.")
for year in range(1, 6):
    tuition = tuition* (1 + aRate)
    print(f"Year {year}: ${tuition:.2f}")
