import os
from datetime import datetime

# CLASS 1: PATIENT

class Patient:

    def __init__(self, patient_id, name, age, gender, phone, blood_group):
        self.__patient_id = patient_id
        self.__name = name
        self.__age = age
        self.__gender = gender
        self.__phone = phone
        self.__blood_group = blood_group

    def get_id(self):
        return self.__patient_id

    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

    def get_blood_group(self):
        return self.__blood_group

    def display(self):
        print(
            f"Patient {self.__patient_id} - {self.__name} "
            f"({self.__age}, {self.__gender}, {self.__blood_group})"
        )

    def to_file(self):
        return (
            f"{self.__patient_id}|{self.__name}|{self.__age}|"
            f"{self.__gender}|{self.__phone}|{self.__blood_group}\n"
        )

# CLASS 2: VISIT

class Visit:

    def __init__(self, patient_id, date, doctor, symptoms, diagnosis, fee):
        self.patient_id = patient_id
        self.date = date
        self.doctor = doctor
        self.symptoms = symptoms
        self.diagnosis = diagnosis
        self.fee = fee

    def to_file(self):
        return (
            f"{self.patient_id}|{self.date}|{self.doctor}|"
            f"{self.symptoms}|{self.diagnosis}|{self.fee}\n"
        )

# CLASS 3: HOSPITAL

class Hospital:

    PATIENT_FILE = "patients.txt"
    VISIT_FILE = "visits.txt"

    BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

    def __init__(self):

        # Create files automatically
        if not os.path.exists(self.PATIENT_FILE):
            open(self.PATIENT_FILE, "w").close()

        if not os.path.exists(self.VISIT_FILE):
            open(self.VISIT_FILE, "w").close()

    # LOAD PATIENTS

    def load_patients(self):

        patients = []

        with open(self.PATIENT_FILE, "r") as f:
            for line in f:
                data = line.strip().split("|")

                if len(data) == 6:
                    p = Patient(
                        data[0], data[1], data[2],
                        data[3], data[4], data[5]
                    )
                    patients.append(p)

        return patients

    # LOAD VISITS

    def load_visits(self):

        visits = []

        with open(self.VISIT_FILE, "r") as f:
            for line in f:
                data = line.strip().split("|")

                if len(data) == 6:
                    v = Visit(
                        data[0], data[1], data[2],
                        data[3], data[4], float(data[5])
                    )
                    visits.append(v)

        return visits

    # REGISTER PATIENT

    def register_patient(self):

        patients = self.load_patients()

        max_id = 0

        for p in patients:
            number = int(p.get_id()[1:])
            max_id = max(max_id, number)

        patient_id = "P" + str(max_id + 1).zfill(4)

        name = input("Enter patient name: ").strip()

        while not name or "|" in name:
            name = input("Enter a valid name: ").strip()

        while True:
            try:
                age = int(input("Enter age: "))
                if age > 0:
                    break
                print("Age must be positive.")
            except ValueError:
                print("Enter a valid age.")

        gender = input("Enter gender (M/F): ").upper().strip()

        while gender not in ["M", "F"]:
            print("Enter M or F.")
            gender = input("Enter gender: ").upper().strip()

        phone = input("Enter phone number: ").strip()

        while not (phone.isdigit() and len(phone) == 10):
            print("Enter a valid 10-digit phone number.")
            phone = input("Enter phone number: ").strip()

        while True:
            blood = input("Enter blood group: ").upper().strip()

            if blood in self.BLOOD_GROUPS:
                break

            print("Invalid blood group!")

        p = Patient(patient_id, name, age, gender, phone, blood)

        with open(self.PATIENT_FILE, "a") as f:
            f.write(p.to_file())

        print("\nPatient registered successfully!")
        print("Patient ID:", patient_id)

    # RECORD VISIT

    def record_visit(self):

        patient_id = input("Enter patient ID: ").upper().strip()

        patients = self.load_patients()

        found = False

        for p in patients:
            if p.get_id() == patient_id:
                found = True
                break

        if not found:
            print("Patient not found!")
            return

        while True:
            date = input("Enter date (DD-MM-YYYY): ").strip()
            try:
                datetime.strptime(date, "%d-%m-%Y")
                break
            except ValueError:
                print("Invalid date format!")

        doctor = input("Enter doctor name: ").strip()
        symptoms = input("Enter symptoms: ").strip()
        diagnosis = input("Enter diagnosis: ").strip()

        if not doctor or not symptoms or not diagnosis:
            print("Doctor, symptoms and diagnosis cannot be empty!")
            return

        while True:
            try:
                fee = float(input("Enter fee: "))
                if fee >= 0:
                    break
                print("Fee cannot be negative.")
            except ValueError:
                print("Enter a valid fee.")

        values = [patient_id, date, doctor, symptoms, diagnosis]

        if any("|" in value or "\n" in value for value in values):
            print("The character | is not allowed!")
            return

        v = Visit(patient_id, date, doctor, symptoms, diagnosis, fee)

        with open(self.VISIT_FILE, "a") as f:
            f.write(v.to_file())

        print("Visit recorded successfully!")

    # PATIENT HISTORY

    def patient_history(self):

        patient_id = input("Enter patient ID: ").upper().strip()

        patients = self.load_patients()
        visits = self.load_visits()

        patient = None

        for p in patients:
            if p.get_id() == patient_id:
                patient = p
                break

        if patient is None:
            print("Patient not found!")
            return

        patient.display()

        print("-" * 65)
        print(f"{'Date':<13}{'Doctor':<15}{'Diagnosis':<20}{'Fee'}")

        total_visits = 0
        total_fees = 0

        for v in visits:

            if v.patient_id == patient_id:

                print(
                    f"{v.date:<13}{v.doctor:<15}"
                    f"{v.diagnosis:<20}{v.fee}"
                )

                total_visits += 1
                total_fees += v.fee

        print("-" * 65)
        print("Total visits:", total_visits)
        print("Total fees: Rs.", total_fees)

    # SEARCH PATIENT

    def search_patient(self):

        keyword = input("Enter ID, name or phone: ").lower().strip()

        patients = self.load_patients()

        found = False

        for p in patients:

            if (keyword in p.get_id().lower()
                    or keyword in p.get_name().lower()
                    or keyword in p.get_phone().lower()):

                p.display()
                print("Phone:", p.get_phone())
                found = True

        if not found:
            print("No matching patient found!")

    # DOCTOR REPORT

    def doctor_report(self):

        visits = self.load_visits()

        doctors = {}

        for v in visits:

            doctor = v.doctor

            if doctor not in doctors:
                doctors[doctor] = {"patients": set(), "fees": 0}

            doctors[doctor]["patients"].add(v.patient_id)
            doctors[doctor]["fees"] += v.fee

        print("\nDOCTOR REPORT")
        print("-" * 45)

        for doctor, data in doctors.items():

            print("Doctor:", doctor)
            print("Patients seen:", len(data["patients"]))
            print("Fees collected: Rs.", data["fees"])
            print("-" * 45)

    # FREQUENT PATIENTS

    def frequent_patients(self):

        visits = self.load_visits()

        counts = {}

        for v in visits:

            counts[v.patient_id] = counts.get(v.patient_id, 0) + 1

        print("\nPATIENTS WITH MORE THAN 3 VISITS")

        found = False

        for patient_id, count in counts.items():

            if count > 3:
                print(patient_id, "- Visits:", count)
                found = True

        if not found:
            print("No frequent visitors found!")

    # BLOOD GROUP COUNT

    def blood_group_count(self):

        patients = self.load_patients()

        counts = {}

        for group in self.BLOOD_GROUPS:
            counts[group] = 0

        for p in patients:
            blood = p.get_blood_group()
            counts[blood] += 1

        print("\nBLOOD GROUP STATISTICS")

        for group, count in counts.items():
            print(group, ":", count)

    # MAIN MENU

    def menu(self):

        while True:

            print("\n========== HOSPITAL MANAGEMENT ==========")
            print("1. Register Patient")
            print("2. Record Visit")
            print("3. Patient History")
            print("4. Search Patient")
            print("5. Doctor Report")
            print("6. Frequent Visitors")
            print("7. Blood Group Count")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.register_patient()

            elif choice == "2":
                self.record_visit()

            elif choice == "3":
                self.patient_history()

            elif choice == "4":
                self.search_patient()

            elif choice == "5":
                self.doctor_report()

            elif choice == "6":
                self.frequent_patients()

            elif choice == "7":
                self.blood_group_count()

            elif choice == "8":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")

# MAIN PROGRAM

hospital = Hospital()
hospital.menu()
