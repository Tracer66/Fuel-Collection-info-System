def read_records():
    records=[]
    with open('fuel.txt','r')as file:
        for line in file:
            parts= line.strip().split(',')
            records.append((parts[0].upper(),float(parts[1])))
        return records

def get_vehicle_status(vehicle_number,records):
    total_liters=0.0
    count=0
    for vehicle,liters in records:
         if vehicle==vehicle_number:
            total_liters+=liters
            count+=1
    return total_liters,count

def add_fuel_record(vehicle_numeber,liters):
    with open("fuel.txt",'a')as file:
        file.write(f'{vehicle_numeber},{liters}\n')
    print("fuel record added successfully.")

#---------Main Program----------

vehicle_number=input("Enter vehicle number: ").strip().upper()
all_records=read_records()

total_liters,total_times= get_vehicle_status(vehicle_number,all_records)

if total_liters>0:
    print(f"Already collected: {total_liters} liters in {total_times} time(s).")
    print(f'Remainder:{25-total_liters} liters and {3-total_times} Times')

if total_liters>=25.0:
    print("You CANNOT collect fuel again this month(limit:25 Liters).")
elif total_times>=3:
    print("You CANNOT collect fuel again this month(Limit: 3 times).")
else:
    try:
        new_liters=float(input("Enter liters to collect: "))
        if (total_liters+new_liters)>25.0:
            print(f"You can only collect {25.0- total_liters} more liters.")
        else:
            add_fuel_record(vehicle_number,new_liters)
    except ValueError:
        print("Invalid input!Please enter a number for liters.")



