raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]

unique_users = set(raw_logs)

print("Is ID05 present?:", "ID05" in unique_users)

print("\nCounts Comparison")
print("------------------")
print("Total log entries:", len(raw_logs))
print("Unique users:", len(unique_users))
print("Duplicates removed:", len(raw_logs) - len(unique_users))

print("\nUnique User IDs:")
print(unique_users)