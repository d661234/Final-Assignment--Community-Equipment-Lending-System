class Equipment:
    def __init__(self, equipment_id, name):
        self._equipment_id = equipment_id
        self._name = name
        self._is_available = True

    def lend(self):
        self._is_available = False

    def return_item(self):
        self._is_available = True

    def get_details(self):
        status = "Available" if self._is_available else "On Loan"
        return f"ID: {self._equipment_id} | Name: {self._name} | Status: {status}"

    def to_dict(self):
        return {
            "equipment_id": self._equipment_id,
            "name": self._name,
            "is_available": self._is_available
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["equipment_id"], data["name"])
        obj._is_available = data["is_available"]
        return obj