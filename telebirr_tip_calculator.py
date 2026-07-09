bill = 5000
friends = ["abel", "henok", "sofoniyas", "biniyam", "nati"]
tip_rate = 0.10


def split_bill(total, friends, tip_rate=0.10):
    tip = total * tip_rate
    total_with_tip = total + tip
    return total_with_tip / len(friends)


each_person = split_bill(bill, friends, tip_rate)

for friend in friends:
    print(f"{friend} should pay: {each_person} ETB")

print(f"Each friend should pay: {each_person} ETB")
print(f"Bill: {bill} ETB")
