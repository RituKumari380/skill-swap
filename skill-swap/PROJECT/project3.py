class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    #    for  Doctor 

class Doctor:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization


        # Appointment:

class Appointment:
    def __init__(self, patient_id, doctor_id, date):
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date

        patient = {
    "id": 101,
    "name": "Ritu",
    "age": 22,
    "disease": "Fever"
}

        patients = {
    101: {
        "name": "Ritu",
        "age": 22,
        "disease": "Fever"
    },
    102: {
        "name": "Rahul",
        "age": 25,
        "disease": "Cold"
    }
}

def add_patient():
    print("Add Patient")

def view_patients():
    print("View Patients")

def book_appointment():
    print("Book Appointment")

def generate_bill():
    print("Generate Bill")

with open("patients.txt", "a") as file:
    file.write("101,Ritu,22,Fever\n")


with open("patients.txt", "r") as file:
    data = file.read()
    print(data)