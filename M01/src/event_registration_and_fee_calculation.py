# . TODO : .Prompt . the . user . to . enter . their . name . and . store . it . in.participant_name
participant_name = input()
# . TODO : .Prompt . the . user . to . enter . their . age . and . store. it . in .participant_age
participant_age = int(input())
# . TODO: .Prompt . the . user . to . enter . their . contribution . amount . and . store . it . in .contribution amount
contribution_amount = float(input())
# . TODO: .Prompt . the . user . to . confirm. if . they . need . transportation . and . store. it . in .needs_transportation
needs_transportation = input() == "True"
#. TODO: .Calculate . the . total . fee, .adding .$20.if . transportation . is . needed
transportation_fee = 20* needs_transportation

# . TODO: . Print. a . summary . of . the . collected . user . information . and . the . total . fee
total_fee = contribution_amount + transportation_fee

print("Event.Registration .Summary:")
print("Name:",participant_name)
print("Age:", participant_age)
print("Contribution amount: $", contribution_amount)
print("Needs .transportation:", needs_transportation)
print("Total.fee: $", total_fee)