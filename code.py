
import os

PATIENT_FILE = "patients.txt"
VISIT_FILE = "visits.txt"

BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


#REGISTER PATIENT

def register_patient():
    patients = []

    if os.path.exists(PATIENT_FILE):
        with open(PATIENT_FILE, "r") as f:
            patients = f.readlines()

    patient_id = "P" + str(len(patients) + 1).zfill(4)

    name = input("Enter patient name: ")
    age = input("Enter age: ")
    gender = input("Enter gender (M/F): ").upper()
    phone = input("Enter phone number: ")

    while True:
        blood = input("Enter blood group: ").upper()
        if blood in BLOOD_GROUPS:
            break
        print("Invalid blood group!")

    with open(PATIENT_FILE, "a") as f:
        f.write(f"{patient_id}|{name}|{age}|{gender}|{phone}|{blood}\n")

    print("Patient registered successfully!")
    print("Patient ID:", patient_id)


#RECORD VISIT

def record_visit():
    patient_id = input("Enter patient ID: ")

    if not os.path.exists(PATIENT_FILE):
        print("No patients registered!")
        return

    found = False

    with open(PATIENT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")
            if data[0] == patient_id:
                found = True
                break

    if not found:
        print("Patient not found!")
        return

    date = input("Enter date (DD-MM-YYYY): ")
    doctor = input("Enter doctor name: ")
    symptoms = input("Enter symptoms: ")
    diagnosis = input("Enter diagnosis: ")
    fee = float(input("Enter fee: "))

    with open(VISIT_FILE, "a") as f:
        f.write(
            f"{patient_id}|{date}|{doctor}|{symptoms}|{diagnosis}|{fee}\n"
        )

    print("Visit recorded successfully!")


# PATIENT HISTORY

def patient_history():
    patient_id = input("Enter patient ID: ")

    if not os.path.exists(PATIENT_FILE):
        print("Patient file not found!")
        return

    patient = None

    with open(PATIENT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")
            if data[0] == patient_id:
                patient = data
                break

    if patient is None:
        print("Patient not found!")
        return

    print("\nPatient", patient[0], "-", patient[1],
          f"({patient[2]}, {patient[3]}, {patient[5]})")

    print("-" * 65)
    print(f"{'Date':<13}{'Doctor':<15}{'Diagnosis':<20}{'Fee'}")

    total_visits = 0
    total_fees = 0

    if os.path.exists(VISIT_FILE):
        with open(VISIT_FILE, "r") as f:
            for line in f:
                data = line.strip().split("|")

                if data[0] == patient_id:
                    print(f"{data[1]:<13}{data[2]:<15}"
                          f"{data[4]:<20}{data[5]}")

                    total_visits += 1
                    total_fees += float(data[5])

    print("-" * 65)
    print("Total visits:", total_visits,
          "| Total fees: Rs.", total_fees)


# SEARCH PATIENTS

def search_patient():
    keyword = input("Enter ID, name or phone: ").lower()

    found = False

    if not os.path.exists(PATIENT_FILE):
        print("No patient records!")
        return

    with open(PATIENT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")

            if (keyword in data[0].lower()
                    or keyword in data[1].lower()
                    or keyword in data[4].lower()):

                print("\nID:", data[0])
                print("Name:", data[1])
                print("Age:", data[2])
                print("Gender:", data[3])
                print("Phone:", data[4])
                print("Blood Group:", data[5])

                found = True

    if not found:
        print("No matching patient found!")


# DOCTOR REPORT

def doctor_report():
    doctors = {}

    if not os.path.exists(VISIT_FILE):
        print("No visit records!")
        return

    with open(VISIT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")

            doctor = data[2]
            fee = float(data[5])

            if doctor not in doctors:
                doctors[doctor] = [0, 0]

            doctors[doctor][0] += 1
            doctors[doctor][1] += fee

    print("\nDoctor Report")
    print("-" * 45)

    for doctor, values in doctors.items():
        print("Doctor:", doctor)
        print("Patients seen:", values[0])
        print("Fees collected: Rs.", values[1])
        print("-" * 45)


# FREQUENT VISTERS

def frequent_patients():
    counts = {}

    if not os.path.exists(VISIT_FILE):
        print("No visit records!")
        return

    with open(VISIT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")
            patient_id = data[0]

            counts[patient_id] = counts.get(patient_id, 0) + 1

    print("\nPatients who visited more than 3 times:")

    found = False

    for patient_id, count in counts.items():
        if count > 3:
            print(patient_id, "- Visits:", count)
            found = True

    if not found:
        print("No frequent visitors found!")


# BLOOD GROUP

def blood_group_count():
    counts = {}

    for group in BLOOD_GROUPS:
        counts[group] = 0

    if not os.path.exists(PATIENT_FILE):
        print("No patient records!")
        return

    with open(PATIENT_FILE, "r") as f:
        for line in f:
            data = line.strip().split("|")
            blood = data[5]

            counts[blood] += 1

    print("\nBlood Group Statistics")

    for group, count in counts.items():
        print(group, ":", count)


# MAIN MENU

def main():
    while True:
        print("\n========== HOSPITAL PATIENT RECORDS ==========")
        print("1. Register Patient")
        print("2. Record Visit")
        print("3. Show Patient History")
        print("4. Search Patient")
        print("5. Doctor Report")
        print("6. Frequent Visitors")
        print("7. Blood Group Count")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_patient()

        elif choice == "2":
            record_visit()

        elif choice == "3":
            patient_history()

        elif choice == "4":
            search_patient()

        elif choice == "5":
            doctor_report()

        elif choice == "6":
            frequent_patients()

        elif choice == "7":
            blood_group_count()

        elif choice == "8":
            print("Thank you!")
            break

        else:
            print("Invalid choice! Try again.")


main()
