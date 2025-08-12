from models import Pets, session


def view_pets(current_user):
    print("--------MY PETS --------")
    for pet in current_user.pets:
        pet.display()





def create_pet(current_user):
    name = input("Pet name")
    species = input("Species: ")
    breed = input("Breed: ")
    age = input("Age: ")

    new_pet = Pets(name=name, species=species, breed=breed, age=age, owner_id=current_user.id)
    session.add(new_pet)
    session.commit()
    print("Pet has been succesfully added")




def update_pet(current_user):
    view_pets(current_user)
    choice = input("Enter name of pet to update: ")

    pet = session.query(Pets).where(Pets.name==choice, Pets.owner_id==current_user.id).first()
    if pet:
        print("To keep information leave fields blank.")
        name = input("Pet name")
        species = input("Species: ")
        breed = input("Breed: ")
        age = input("Age: ")
        if name:
            pet.name = name 
        if species:
            pet.species = species
        if breed:
            pet.breed = breed
        if age:
            pet.age = age
        session.commit()
        print("---------UPDATED PET-----------")
        pet.display()
    else:
        print("Invalid pet selection")    


def delete_pet(current_user):
    view_pets(current_user)
    choice = input("enter pet's name you'd like to delete")
    pet = session.query(Pets).where(Pets.name==choice, Pets.owner_id==current_user.id).first()
    if pet:
        confirm = input("Confirm you want to delete this pet by typing 'delete'")
        if confirm == 'delete':
            session.delete(pet)
            session.commit()
            print("You have successfully removed this pet.")
        else:
            print("Could find that pet.")




