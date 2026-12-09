print("Premium seat = Rs 18000\nDiamond seat = Rs 10000\nPlatinum seat = Rs 7500\nGold seat = 5000\nSilver seat = Rs 2000\nFree Entry")

x = int(input("\nEnter amount according to your sellected seat: "))

if x == 18000:
    print("Premium seat Booked successfully")
elif x == 10000:
    print("Diamond seat Booked successfully")
elif x == 7500:
    print("Platinum seat Booked successfully")
elif x == 5000:
    print("Gold seat Booked successfully")
elif x == 2000:
    print("Silver seat Booked successfully")
else:
    print("No seat found according to your amount\n\n!!!!But Free Entry availabel!!!! EEEEnjoy")
