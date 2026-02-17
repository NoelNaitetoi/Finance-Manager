from operator import truediv

print("----Personal finance manager----")
income=float(input("Income is Kes: "))
balance=income #start with our balance at full income ammount
total_needs=0
total_wants=0

while True:
    print("Current balance is Kes :",balance)
    name=input("Enter expense name  or type 'done' to finish:")
    if name == "done":
        break
    category=input("Is this a 'Need' or a 'Want'?:").lower().strip()
    cost=float(input("How much did {name} your cost? in Kes: "))
    if category == "need":
        total_needs+=cost
    elif category == "want":
        total_wants=cost
    else:
        print("Category not recognized added to  'Want' by default")
        total_wants+=cost
    balance-=cost
needs_percentage=(total_needs/income)*100
wants_percentage=(total_wants/income)*100
print("Budget analysis")
print("Needs:",total_needs)
print("Wants:",total_wants)
print("Needs percentage:",needs_percentage)
print("Wants percentage:",wants_percentage)
print("Remaining balance:",balance)
if needs_percentage> 50:
    print(" Your needs are over 50% of your income consider cutting costst"
          )
print("Total remaining is Kes:",balance)

