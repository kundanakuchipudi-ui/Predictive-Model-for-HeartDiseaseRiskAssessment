from pymongo import MongoClient

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Test connection
client.admin.command("ping")
print("MongoDB connected successfully!")

# Database and collection
db = client["employeeDB"]
col = db["employees"]

mylist = [
    {"roll_no": 101, "name": "Aarav", "department": "Computer Science", "semester": 3, "cgpa": 8.5},
    {"roll_no": 102, "name": "Diya", "department": "Information Technology", "semester": 2, "cgpa": 9.1},
    {"roll_no": 103, "name": "Rohan", "department": "Electronics", "semester": 4, "cgpa": 8.2},
    {"roll_no": 104, "name": "Sneha", "department": "Computer Science", "semester": 1, "cgpa": 8.9},
    {"roll_no": 105, "name": "Arjun", "department": "Mechanical", "semester": 5, "cgpa": 7.8},
    {"roll_no": 106, "name": "Meera", "department": "Civil", "semester": 3, "cgpa": 8.7},
    {"roll_no": 107, "name": "Kabir", "department": "Electrical", "semester": 6, "cgpa": 7.9},
    {"roll_no": 108, "name": "Ananya", "department": "Computer Science", "semester": 2, "cgpa": 9.3},
    {"roll_no": 109, "name": "Vivaan", "department": "Information Technology", "semester": 4, "cgpa": 8.4},
    {"roll_no": 110, "name": "Ishita", "department": "Computer Science", "semester": 5, "cgpa": 9.0}
]

# Insert records only once
if col.count_documents({}) == 0:
    col.insert_many(mylist)
    print("Records inserted successfully!")
else:
    print("Records already exist.")

# Display records
for doc in col.find({}, {"_id": 0}):
    print(doc)

client.close()