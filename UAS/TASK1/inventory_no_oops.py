import csv
inv = {}
dmg = {}

try:
    with open('UAS/TASK1/inventory_no_oop.csv', mode='r') as file:
        csvFile = csv.reader(file)
        for row in csvFile:
            inv[row[0]] = {
                "itemID": row[1],
                "qty": int(row[2]),
                "price": int(row[3])
            }
    IdNum=0
    for itm in inv:
        num=int(inv[itm]["itemID"][3:])
        if num>IdNum:
            IdNum=num

except FileNotFoundError:
    file= open('UAS/TASK1/inventory.csv', mode='w')
    file.close()
    IdNum=0

try:
    with open('UAS/TASK1/damage_log.csv', mode='r') as file:
        csvFile = csv.reader(file)
        for row in csvFile:
            dmg[row[0]] = {
                "Id": row[1],
                "qty": int(row[2]),
                "reason": row[3],
                "date": row[4]
            }

except FileNotFoundError:
    file= open('UAS/TASK1/damage_log.csv', mode='w')
    file.close()

def add():
    itm= input("Enter item name:")
    q= input("Enter quantity:")
    p= input("Enter price:")
    try:
        q= int(q)
        p= int(p)
    except ValueError:
        print("Error: Quantity and price must be numbers.")
        return
    items=inv.keys()
    z=0
    for i in items:
        if itm==i:
            print("Warning: Item already exists as ", inv[i]["itemID"], "(qty: ", inv[i]["qty"])
            if (input("Add to the existing quantity? (y/n)") == "y"):
                inv[i]["qty"]+= q
            z=1
            break
    if z==0:
        global IdNum
        inv[itm]= {
            "itemID": "ITM"+str(IdNum+1),
            "qty": q,
            "price": p
        }
        IdNum += 1
    return

def view():
    print("Inventory:")
    for i in inv:
        print(i, "ID:", inv[i]["itemID"], "Qty:", inv[i]["qty"], "Price per item:", inv[i]["price"])

def edit():
    id= input("Enter item ID to edit:")
    for itm in inv:
        if inv[itm]["itemID"] == id:
            ch= int(input("enter 1 to edit quantity, 2 to edit price, 3 to edit name: "))
            if ch == 1:
                z=input("Enter new quantity:")
                try:
                    z=int(z)
                except ValueError:
                    print("Error: Input must be a number.")
                    return
                inv[itm]["qty"]= z
            elif ch == 2:
                z=input("Enter new price:")
                try:
                    z=int(z)
                except ValueError:
                    print("Error: Input must be a number.")
                    return
                inv[itm]["price"]= z
            elif ch == 3:
                z= input("Enter new Name: ")
                inv[z]= inv.pop(itm)
            else:
                print("Invalid choice.")
            return
    print("Item not found.")

def remove():
    id= input("Enter item ID to remove: ")
    for itm in inv:
        if inv[itm]["itemID"] == id:
            inp= input("Are you sure you want to remove this item? (y/n): ")
            if inp.lower() != "y":
                print("Item not removed.")
                return
            del inv[itm]
            print("Item removed.")
            return
    print("Item not found.")

def search():
    itm_name= input("Enter item name to search: ")
    z=0
    for itm in inv:
        if itm_name in itm:
            print(itm)
            z=1
    if z==0:
        print("No match found.")
    return

def sort():
    print("Sort by: 1. Name 2. Quantity ")
    choice= input("Enter choice:")
    if choice == "1":
        sorted_items= sorted(inv.items())
    elif choice == "2":
        sorted_items= sorted(inv.items(), key=lambda x: x[1]["qty"])
    else:
        print("Invalid choice.")
        return
    for itm in sorted_items:
        print("Name: ", itm[0], "ID: ", itm[1]["itemID"], "Qty: ", itm[1]["qty"], "Price per item: ", itm[1]["price"])

def zero():
    z=0
    for itm in inv:
        if inv[itm]["qty"] == 0:
            print(itm, "ID:", inv[itm]["itemID"], "Qty:", inv[itm]["qty"], "Price per item:", inv[itm]["price"])
            z=1
    if z==0:
        print("No items with zero quantity.")

def bad():
    inp= input("Enter item ID to record bad quantity:")
    for itm in inv:
        if inv[itm]["itemID"] == inp:
            bad_qty= int(input("Enter bad quantity:"))
            if bad_qty > inv[itm]["qty"]:
                print("Error: Bad quantity exceeds available quantity.")
            else:
                rsn= input("Enter reason for bad quantity: ")
                inv[itm]["qty"] -= bad_qty
                date= input("Enter date when item damaged: ")
                # if inp in dmg:
                #     dmg[inp]["qty"] += bad_qty
                #     dmg[inp]["reason"] = rsn
                #     dmg[inp]["date"] = date
                # else:
                n=len(dmg)
                dmg[n+1] = {"Id": inp,"qty": bad_qty, "reason": rsn, "date": date}
                print(dmg[n+1]["qty"], "units of", dmg[n+1]["Id"], "damaged.", "Reason:", dmg[n+1]["reason"], "on",dmg[n+1]["date"])
                print("Bad quantity recorded.")
            return
    print("Item not found.")

def log():
    print("Damaged items log:")
    for srno in dmg:
        print(dmg[srno]["Id"], "Qty:", dmg[srno]["qty"], "Reason:", dmg[srno]["reason"], "on", dmg[srno]["date"])

def save():
    with open('UAS/TASK1/inventory_no_oop.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        for itm in inv:
            writer.writerow([itm, inv[itm]["itemID"], inv[itm]["qty"], inv[itm]["price"]])
    print("Inventory saved to inventory_no_oop.csv.")
    with open('UAS/TASK1/damage_log.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        for srno in dmg:
            writer.writerow([srno, dmg[srno]["Id"], dmg[srno]["qty"], dmg[srno]["reason"], dmg[srno]["date"]])
    print("Damage log saved to damage_log.csv.")

while True:
    inp= input("Inventory> ")
    if(inp== "exit"):
        ch= input("Do you want to save changes before exiting? (y/n)? ")
        if ch == "y":
            save()
        break
    elif(inp== 'add'):
        add()
    elif(inp == "view"):
        view()
    elif(inp== "edit"):
        edit()
    elif(inp== "remove"):
        remove()
    elif(inp== "search"):
        search()
    elif(inp== "sort"):
        sort()
    elif(inp=="help"):
        print("add, view, edit, remove, search, sort, zero, bad, log, save, exit")
    elif(inp=="zero"):
        zero()
    elif(inp=="bad"):
        bad()
    elif(inp=="log"):
        log()
    elif(inp=="save"):
        save()
    else:
        print("Invalid command. Type 'help' for a list of commands.")

