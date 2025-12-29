raw_voters=["Amit","Rahul","Krish","Rudra","Harshit","Atharv","Adarsh","Rishabh","Priyansu"]
unique_voters= set(raw_voters)
registered_voters= set(raw_voters)

print("Total Unique Voters:", len(unique_voters))
print("Registered Voters:", unique_voters)
print()

voted_names=["Amit","Rahul","Rudra","Harshit","Atharv","Adarsh","Rishabh","Priyansu","Sachin"]
voted_names=set(voted_names)
print()

print("The people who voted",len(raw_voters))
print("Registered Voters",len(registered_voters))
print("people who voted",voted_names)






# Your data
raw_voters = ["Amit","Rahul","Krish","Rudra","Harshit","Atharv","Adarsh","Rishabh","Priyansu"]
registered_voters = set(raw_voters)  # Unique registered voters

voted_names = ["Amit","Rahul","Rudra","Harshit","Atharv","Adarsh","rishabh","Priyansu","Sachin"]
voted = set(voted_names)  # Convert to set (note: "rishabh" has lowercase 'r')

print("Polling Booth: ABC")
print("="*50)
print()

# Basic info
print(f"Total Registered Voters: {len(registered_voters)}")
print(f"Registered Voters: {registered_voters}")
print()

print(f"Total People Who Tried to Vote: {len(voted)}")
print(f"People Who Voted: {voted}")
print()

# Key Analysis Using Sets!

# 1. Who voted properly? (Name in BOTH lists)
properly_voted = registered_voters.intersection(voted)
print("Properly Voted (Registered + Actually Voted):")
print(properly_voted)
print(f"Count: {len(properly_voted)}")
print()

# 2. Who was registered but DID NOT vote?
did_not_vote = registered_voters - voted  # Difference
print("Registered but Did NOT Vote:")
print(did_not_vote)
print(f"Count: {len(did_not_vote)}")
print()

# 3. Who voted but was NOT registered? (Invalid!)
invalid_votes = voted - registered_voters
print("Voted but NOT Registered (Invalid/Issue):")
print(invalid_votes)  # This will show 'Sachin' and possibly 'rishabh'
print(f"Count: {len(invalid_votes)}")
print()

# Summary
print("="*50)
print("             FINAL REPORT")
print("="*50)
print(f"Total Registered          : {len(registered_voters)}")
print(f"Proper Votes              : {len(properly_voted)}")
print(f"Missing Votes             : {len(did_not_vote)}")
print(f"Invalid/Extra Votes       : {len(invalid_votes)}")
print(f"Voter Turnout             : {(len(properly_voted)/len(registered_voters)*100):.2f}%")