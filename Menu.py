from Member import Member
from Equipment import Equipment
from Loan import Loan
from Data_manager import DataManager

class MenuSystem:
    def __init__(self):
        self.members = []
        self.equipment = []
        self.loans = []
        self.load_data()

    def load_data(self):
        members_data = DataManager.load_data("members.json")
        self.members = [Member.from_dict(m) for m in members_data]
        
        equipment_data = DataManager.load_data("equipment.json")
        self.equipment = [Equipment.from_dict(e) for e in equipment_data]
        
        loans_data = DataManager.load_data("loans.json")
        self.loans = [Loan.from_dict(l) for l in loans_data]

    def save_data(self):
        DataManager.save_data("members.json", [m.to_dict() for m in self.members])
        DataManager.save_data("equipment.json", [e.to_dict() for e in self.equipment])
        DataManager.save_data("loans.json", [l.to_dict() for l in self.loans])

    def run(self):
        while True:
            print("\n--- Community Equipment Lending System ---")
            print("1. Add Member")
            print("2. Add Equipment")
            print("3. View Members")
            print("4. View Equipment")
            print("5. Lend Equipment")
            print("6. View Loans")
            print("7. Return Equipment")
            print("8. Exit")

            choice = input("Select an option (1-8): ")

            if choice == "1":
                self.add_member()
            elif choice == "2":
                self.add_equipment()
            elif choice == "3":
                self.view_members()
            elif choice == "4":
                self.view_equipment()
            elif choice == "5":
                self.create_loan()
            elif choice == "6":
                self.view_loans()
            elif choice == "7":
                self.return_equipment()
            elif choice == "8":
                self.save_data()
                print("Goodbye!...")
                break
            else:
                 print("❌ Selected number not available. Please choose between 1 and 8.")

    def add_member(self):
        mid = input("Member ID: ")
        name = input("Name: ")
        contact = input("Contact: ")
        self.members.append(Member(mid, name, contact))
        self.save_data()
        print("Member added.")

    def add_equipment(self):
        eid = input("Equipment ID: ")
        name = input("Equipment Name: ")
        self.equipment.append(Equipment(eid, name))
        self.save_data()
        print("Equipment added.")

    def view_members(self):
        print("\n--- Members ---")
        for m in self.members:
            print(m.get_details())

    def view_equipment(self):
        print("\n--- Equipment ---")
        for e in self.equipment:
            print(e.get_details())

    def create_loan(self):
        m_id = input("Member ID for loan: ")
        e_id = input("Equipment ID for loan: ")
        
        # Find objects
        member = next((m for m in self.members if m._member_id == m_id), None)
        item = next((e for e in self.equipment if e._equipment_id == e_id), None)

        if member and item:
            if item._is_available:
                item.lend()
                self.loans.append(Loan(m_id, e_id))
                self.save_data()
                print(f"Loan successful: {item._name} to {member._name}")
            else:
                print("Error: Item is already on loan.")
        else:
            print("Error: Invalid Member or Equipment ID.")

    def view_loans(self):
        print("\n--- Active Loans ---")
        for loan in self.loans:
            print(loan.get_details())

    def return_equipment(self):
        m_id = input("Member ID: ")
        e_id = input("Equipment ID: ")
        
        # Find the loan
        loan = next((l for l in self.loans if l.member_id == m_id and l.equipment_id == e_id), None)
        if loan:
            # Find the equipment and return it
            item = next((e for e in self.equipment if e._equipment_id == e_id), None)
            if item:
                item.return_item()
                self.loans.remove(loan)
                self.save_data()
                print(f"Equipment {e_id} returned by member {m_id}")
            else:
                print("Error: Equipment not found.")
        else:
            print("Error: No such loan found.")