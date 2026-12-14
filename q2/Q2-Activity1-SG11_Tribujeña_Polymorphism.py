class Patient:
    def __init__(self, name: str, bill_amount: float):
        self.__name = name
        self.__bill_amount = bill_amount

    def get_name(self) -> str:
        return self.__name

    def set_name(self, name: str):
        self.__name = name

    def get_bill_amount(self) -> float:
        return self.__bill_amount

    def set_bill_amount(self, bill_amount: float):
        self.__bill_amount = bill_amount

    def calculate_bill(self) -> float:
        return self.__bill_amount

    def display_patient_type(self):
        print("Patient Type: Regular Patient.")


class SeniorPatient(Patient):
    def calculate_bill(self) -> float:
        return self.get_bill_amount() * 0.80  # 20% discount

    def display_patient_type(self):
        print("Patient Type: Senior Citizen")


class PhilhealthPatient(Patient):
    def calculate_bill(self) -> float:
        return self.get_bill_amount() * 0.85  # 15% discount

    def display_patient_type(self):
        print("Patient Type: PhilHealth Member")


# Example usage
if __name__ == "__main__":
    p1 = Patient("Juan Dela Cruz", 10000.0)
    p2 = SeniorPatient("Maria Santos", 10000.0)
    p3 = PhilhealthPatient("Pedro Reyes", 10000.0)

    for patient in (p1, p2, p3):
        print(f"Name: {patient.get_name()}")
        patient.display_patient_type()
        print(f"Final Bill: {patient.calculate_bill():.2f}\n")