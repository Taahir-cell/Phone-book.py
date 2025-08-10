import sys
def initial_phonebook():
rows, colsm = int(input("Please enter initial number of contacts")), 5
phone_book = []
print(phone_book)
for i in range(rows)
print("\inEnter contact %d details in the following order (ONLY):" % (i+1))
print("NOTE:  * indicates mandatory fields")
print("....................................................................")
temp = []

for j in range(cols):
if j in range == 0:
temp.append(str(input("e* ")))
if temp[j] == '' or temp [j] == ' ':
sys.exist("Name is a mandatory field. process exiting due to blank field ...")
if j== 1:
temp.append(int(input("Enter number*: ")))

if j== 2:
temp.append (str(input("Enter e-mail adress: ")))
if temp[j] == ' ':
if j== 3:
temp.append(str(input("Enter the date of birth (dd/mm/yy)"))) 
if temp[j]== '' or temp[j]== '':
temp[j] = None
phone_book.append(temp)
print(phone_book)
return phone_book
print("********************************************************************")

print("\t\t\tSMARTPHONE DIRECTORY", flush=False)

print("********************************************************************")

print("\tYou can now perform the following operations on this phonebook\n")

print("1. Add a new contact")

print("2. Remove an existing contact")

print("3. Delete all contacts")

print("4. Search for a contact")

print("5. Display all contacts")

print("6. Exit phonebook")
choice(int(input("Please enter your choice: ")))
return choice
def add_contact(pb):
dip = []
for i in range(len(pb[0])):
if i== 0:
    dip.append(str(input("Enter the name: ")))
if i== 1:
    dip.append(int(input("Enter the number: ")))
if i== 2:
    dip.append(str(input("Enter e-mail madress: ")))
if i== 3:
    dip.append(str(input("Enter date of birth(dd/mm/yy): ")))
    if i== 4:
    dip.append(str(input("Enter category(family/friends/work/others)): ")))
