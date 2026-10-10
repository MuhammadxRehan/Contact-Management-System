Main_File = "contacts.txt"


def add_contact():
    number = input("Enter number to Add (11 digits): ")
    name  = input("Enter Name: ")
    with open(Main_File, "a") as file:
        file.write(name + ':' + number +'\n')
        print("Contact added successfuly!")


def view_contact():
    try: 
        with open(Main_File, "r") as file:  
            data = file.readlines()  
            if not data:   
                print('Phonebook is Empty!')
            else: 
                for line in data:  
                    name, number = line.strip().split(':')  
                    print(f'name {name} : number {number}')  

    except FileNotFoundError: 
        print('No Contact found!') 



def delete_contact():
    contact_name = input("Enter Contact name: ")
    updated = []
    found = False

    try:
        with open(Main_File , 'r') as file:
            for line in file:
                name , number = line.strip().split(':')
                if contact_name.lower() != name.lower():
                    updated.append(line)
                else:
                    found = True

        with open(Main_File, 'w') as file:
            file.writelines(updated)
        
        if found:
            print('contact deleted!')
        else:
            print('PhoneBook not found!')
    except FileNotFoundError:
        print('phoneBook File not found')                 





while True:
    print('\n---Phone menu---')
    print('1. Add contact')
    print('2. View contact')
    print('3. Delete contact')
    print('4. Exit')

    choice = input('Enter your choice:')

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contact()

    elif choice == '3':
        delete_contact()
    elif choice == '4':
        print('Exiting Phonebook')
        break
    else:
        print('Invalid choice')


    