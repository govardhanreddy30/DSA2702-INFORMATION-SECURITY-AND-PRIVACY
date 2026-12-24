import hashlib

# Confidentiality: only authorised users may read the file
acl = {"payroll.txt": {"alice", "hr_admin"}}
def read_file(user, name):
    return "ACCESS GRANTED" if user in acl.get(name, set()) else "ACCESS DENIED"

# Integrity: a hash exposes any modification
original = b"Salary: 50000"
stored_hash = hashlib.sha256(original).hexdigest()
def is_intact(data):
    return hashlib.sha256(data).hexdigest() == stored_hash

# Availability: uptime percentage for a 30-day month
def availability(total_min, down_min):
    return round((total_min - down_min) / total_min * 100, 3)

print("Confidentiality (alice)  :", read_file("alice", "payroll.txt"))
print("Confidentiality (mallory):", read_file("mallory", "payroll.txt"))
print("Integrity (original)     :", is_intact(b"Salary: 50000"))
print("Integrity (tampered)     :", is_intact(b"Salary: 90000"))
print("Availability             :", availability(43200, 43), "%")

