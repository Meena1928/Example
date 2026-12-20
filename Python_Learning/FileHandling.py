
import csv

try:
    # Read the input CSV file
    with open("employees.csv", "r") as file:

        reader = csv.DictReader(file)

        filtered_employees = []

        # Process each employee record
        for row in reader:

            salary = float(row["Salary"])

            if salary > 30000:
                filtered_employees.append(row)

    # Write filtered records into a new CSV file
    with open("filtered_employees.csv", "w", newline="") as file:

        fieldnames = ["Name", "Department", "Salary"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(filtered_employees)

    print("Filtered employee data written successfully!")

except FileNotFoundError:
    print("Error: Input CSV file not found.")

except ValueError:
    print("Error: Invalid salary value found.")

except KeyError:
    print("Error: Required column is missing.")

except PermissionError:
    print("Error: Permission denied while accessing the file.")

except Exception as e:
    print("Something went wrong:", e)

finally:
    print("CSV processing completed.")
