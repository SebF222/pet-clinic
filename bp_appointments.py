from models import Owners, Pets, Vets, session, Appointments
from datetime import datetime



date_format = "%Y-%m-%d" 


today = datetime.strptime("2025-08-11", date_format)





def create_appointment(current_user):
    print("who is this Appointment for? ")
    for pet in current_user.pet:
        pet.display()
    choice = input("Enter pet name: ")

    pet = session.query(Pets).where(Pets.name==choice, Pets.owner_id==current_user.id).first()
    if pet:
        print(f"WHo do you wish to see {pet.name}")
        all_vets = session.query(Vets).all()
        for vet in all_vets:
            print("---------------------")
            vet.display()
        vet_name = input("Enter Vet Name: ")
        vet = session.query(Vets).where(Vets.name.ilike(vet_name)).first()
        if vet:
            appointment_date = input(f"When would you like {pet.name} to see {vet.name}: (YYYY-MM-DD) ")
            notes = input(f"Whats the issue {pet.name} has been having? ")
            date_obj = datetime.strptime(appointment_date, date_format) 

            new_apt = Appointments(pet_is=pet.id, veterinarian_id=vet.id, appointment_date=date_obj, notes=notes)
            session.add(new_apt)
            session.commit()
            print(f"{pet.name} is all set to see {vet.name} on {appointment_date}")
            return
        else: 
            print("Invalid pet name")
    else:
        print("Invalid pet option.")

def view_appointments(current_user):
   for pet in current_user.pets:
       print(f"{pet.name}'s Appointments: ")
       for appointment in pet.appointments:
           print("---------------")
           appointment.display()
           


def reschedule_appointment(current_user):
    view_appointments(current_user)
    choice = input("Select appointment by id: ")
    appointment = session.get(Appointments, choice)
    if appointment and appointment.pet.owner.id == current_user.id:
        new_date = input("Enter new date: (YYYY-MM-DD) ")
        new_date = datetime.strptime(new_date, date_format)
        appointment.appointment_date = new_date
        session.commit()
        print(f"Rescheduled appointment for {new_date}")
    else:
        print("Invalid selection")



def complete_appointment(current_user):
    view_appointments(current_user)
    choice = input("Select appointment by id: ")
    appointment = session.get(Appointments, choice)
    if appointment and appointment.pet.owner_id == current_user.id:
        appointment.status = 'Complete'
        session.commit()
        print("Successfully completed appointment!")
        print("--------------------------------------")
        appointment.display()
    else:
        print("Invalid Selection")