import os

# CREATE 
# ==========

def agregar_blocker():
    blocker = input("Enter your daily blocker: ")

    with open("database.txt", "a") as archivo:
        archivo.write(blocker + "\n")

    print("Blocker saved successfully.")


# READ
# ========

def mostrar_blockers():
    if os.path.exists("database.txt"):

        with open("database.txt", "r") as archivo:
            lineas = archivo.readlines()

            if len(lineas) == 0:
                print("No blockers found.")
            else:
                print("\n--- Team Blockers ---")
                for i, linea in enumerate(lineas, start=1):
                    print(f"{i}. {linea.strip()}")
    else:
        print("Database file does not exist.")


# DELETE 
# ==========

def eliminar_blocker():
    if not os.path.exists("database.txt"):
        print("Database file does not exist.")
        return

    with open("database.txt", "r") as archivo:
        lineas = archivo.readlines()

    if len(lineas) == 0:
        print("No blockers to delete.")
        return

    print("\n--- Blockers ---")
    for i, linea in enumerate(lineas, start=1):
        print(f"{i}. {linea.strip()}")

    try:
        opcion = int(input("Choose the number to delete: "))

        if 1 <= opcion <= len(lineas):
            eliminado = lineas.pop(opcion - 1)

            with open("database.txt", "w") as archivo:
                archivo.writelines(lineas)

            print(f"Deleted: {eliminado.strip()}")
        else:
            print("Invalid number.")
    except:
        print("Invalid input.")


# UPDATE 
# ===========

def sobrescribir_archivo():
    if os.path.exists("database.txt"):

        confirmacion = input("This will overwrite the file. Continue? (yes/no): ")

        if confirmacion.lower() == "yes":
            nuevo = input("Enter new content: ")

            with open("database.txt", "w") as archivo:
                archivo.write(nuevo + "\n")

            print("File overwritten successfully.")
        else:
            print("Operation cancelled.")
    else:
        print("Database file does not exist.")


# MAIN MENU
# =================

def menu():
    avanzando= True
    while avanzando:
        print("\n=== Team Daily Status ===")
        print("1. Add blocker")
        print("2. Show blockers")
        print("3. Delete blocker")
        print("4. Overwrite file")
        print("5. Exit")

        opcion = input("Choose an option: ")

        if opcion == "1":
            agregar_blocker()
        elif opcion == "2":
            mostrar_blockers()
        elif opcion == "3":
            eliminar_blocker()
        elif opcion == "4":
            sobrescribir_archivo()
        elif opcion == "5":
            print("Leaving...")
            avanzando= False
        else:
            print("Invalid option.")


# EXECUTION
# =========

menu()

#Protocol Selection (3-C Rule)
# The file error is preventing the system from saving data correctly.
# The issue is blocking my work.
# Please let me know if you need more information.

#Vocabulary Integration 
# This program uses persistence to store data in a file.
# It allows the user to fetch and display the data.
# The program prevents overwrite by asking for confirmation.
# If there is a problem, I will reach out to the team.