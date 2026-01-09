import os
CLAIM_FILE = "claims.txt"
SUPPORT_FILE = "support.txt"
def add_claim():
    claim_id = input("Enter Claim ID: ")
    customer_name = input("Enter Customer Name: ")
    policy_type = input("Enter Policy Type: ")
    amount = input("Enter Claim Amount: ")
    status = "Pending"
    with open(CLAIM_FILE, "a") as file:
        file.write(f"{claim_id},{customer_name},{policy_type},{amount},{status}\n")
    print("Claim added successfully\n")
def view_claims():
    if not os.path.exists(CLAIM_FILE):
        print("No claims found\n")
        return
    print("\nClaims Dashboard")
    with open(CLAIM_FILE, "r") as file:
        for line in file:
            claim = line.strip().split(",")
            print(f"ID:{claim[0]} Name:{claim[1]} Policy:{claim[2]} Amount:{claim[3]} Status:{claim[4]}")
    print()
def update_claim_status():
    claim_id = input("Enter Claim ID: ")
    new_status = input("Enter Status (Approved/Rejected/Pending): ")

    if not os.path.exists(CLAIM_FILE):
        print("Claims file not found\n")
        return
    updated = False
    lines = []
    with open(CLAIM_FILE, "r") as file:
        lines = file.readlines()
    with open(CLAIM_FILE, "w") as file:
        for line in lines:
            claim = line.strip().split(",")
            if claim[0] == claim_id:
                claim[4] = new_status
                updated = True
            file.write(",".join(claim) + "\n")
    if updated:
        print("Claim status updated\n")
    else:
        print("Claim not found\n")
def support_request():
    customer_name = input("Enter Customer Name: ")
    issue = input("Enter Issue: ")
    with open(SUPPORT_FILE, "a") as file:
        file.write(f"{customer_name},{issue}\n")
    print("Support request submitted\n")
def dashboard():
    while True:
        print("Insurance Claims Management System")
        print("1. Add Claim")
        print("2. View Claims")
        print("3. Update Claim Status")
        print("4. Support")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_claim()
        elif choice == "2":
            view_claims()
        elif choice == "3":
            update_claim_status()
        elif choice == "4":
            support_request()
        elif choice == "5":
            print("Exit")
            break
        else:
            print("Invalid choice\n")
dashboard()