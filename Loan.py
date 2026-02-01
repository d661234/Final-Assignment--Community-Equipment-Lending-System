class Loan:
    def __init__(self, member_id, equipment_id):
        self.member_id = member_id
        self.equipment_id = equipment_id

    def get_details(self):
        return f"Member {self.member_id} borrowed Equipment {self.equipment_id}"

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "equipment_id": self.equipment_id
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["member_id"], data["equipment_id"])