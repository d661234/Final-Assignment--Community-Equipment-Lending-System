from Person import Person

class Member(Person):
    def __init__(self, member_id, name, contact):
        super().__init__(name, contact)
        self._member_id = member_id

    def get_details(self):
        return f"ID: {self._member_id} | Name: {self._name} | Contact: {self._contact}"

    def to_dict(self):
        return {
            "member_id": self._member_id,
            "name": self._name,
            "contact": self._contact
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["member_id"], data["name"], data["contact"])