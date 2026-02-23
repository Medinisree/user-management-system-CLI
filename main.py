from typing import List
import json
import random
from datetime import datetime, timedelta


# -------- Core Functions --------

def write_json(filepath: str, data: dict) -> str:
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return f"Successfully wrote JSON data to '{filepath}'"
    except Exception as e:
        return f"Error writing JSON: {str(e)}"


def read_json(filepath: str) -> str:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return json.dumps(data, indent=2)
    except Exception as e:
        return f"Error reading JSON: {str(e)}"


def generate_sample_users(
        first_names: List[str],
        last_names: List[str],
        domains: List[str],
        min_age: int,
        max_age: int
) -> dict:

    users = []
    count = len(first_names)

    for i in range(count):
        first = first_names[i]
        last = last_names[i % len(last_names)]
        domain = domains[i % len(domains)]
        email = f"{first.lower()}.{last.lower()}@{domain}"

        user = {
            "id": i + 1,
            "firstName": first,
            "lastName": last,
            "email": email,
            "username": f"{first.lower()}{random.randint(100, 999)}",
            "age": random.randint(min_age, max_age),
            "registeredAt": (datetime.now() - timedelta(days=random.randint(1, 365))).isoformat()
        }
        users.append(user)

    return {"users": users, "count": len(users)}


def delete_user_by_id(data: dict, user_id: int):
    data["users"] = [u for u in data["users"] if u["id"] != user_id]
    data["count"] = len(data["users"])
    return data


def update_user_by_id(data: dict, user_id: int, field: str, new_value):
    for user in data["users"]:
        if user["id"] == user_id:
            if field in user:
                user[field] = new_value
                return data
    return data


# -------- Main Application --------

if __name__ == "__main__":
    print("=" * 60)
    print("Advanced Offline User Management System")
    print("=" * 60)
    print("Available Commands:")
    print("  generate 5 users")
    print("  make users aged 25-35 with company.com emails")
    print("  save to users.json")
    print("  show users.json")
    print("  delete user 2")
    print("  update user 1 age 40")
    print("  exit")
    print("=" * 60)

    last_generated_data = None

    first_names_master = ["John", "Jane", "Mike", "Alice", "David", "Emma", "Chris", "Olivia"]
    last_names_master = ["Smith", "Jones", "Brown", "Taylor"]

    while True:
        user_input = input("\nYou: ").strip().lower()

        if user_input in ["exit", "quit", "q", ""]:
            print("Goodbye!")
            break

        try:
            # Default values
            count = 3
            min_age = 18
            max_age = 60
            domain = "gmail.com"

            words = user_input.split()

            # Extract number
            for word in words:
                if word.isdigit():
                    count = int(word)

            # Extract age range
            if "aged" in user_input:
                age_part = user_input.split("aged")[1].split()[0]
                min_age, max_age = map(int, age_part.split("-"))

            # Extract domain
            if "with" in user_input and "emails" in user_input:
                domain = user_input.split("with")[1].split("emails")[0].strip()

            # GENERATE USERS
            if any(cmd in user_input for cmd in ["generate", "make", "create"]):
                selected_first_names = random.sample(
                    first_names_master,
                    min(count, len(first_names_master))
                )

                users_data = generate_sample_users(
                    selected_first_names,
                    last_names_master,
                    [domain],
                    min_age,
                    max_age
                )

                last_generated_data = users_data

                print("\nGenerated Users:\n")
                print(json.dumps(users_data, indent=2))
                continue

            # SAVE USERS
            if user_input.startswith("save") and last_generated_data:
                filename = user_input.split("to")[1].strip()
                print(write_json(filename, last_generated_data))
                continue

            # SHOW FILE
            if user_input.startswith("show"):
                filename = user_input.split("show")[1].strip()
                print(read_json(filename))
                continue

            # DELETE USER
            if user_input.startswith("delete") and last_generated_data:
                user_id = int(words[-1])
                last_generated_data = delete_user_by_id(last_generated_data, user_id)
                print(f"User {user_id} deleted.")
                print(json.dumps(last_generated_data, indent=2))
                continue

            # UPDATE USER
            if user_input.startswith("update") and last_generated_data:
                user_id = int(words[2])
                field = words[3]
                new_value = words[4]

                if field == "age":
                    new_value = int(new_value)

                last_generated_data = update_user_by_id(
                    last_generated_data,
                    user_id,
                    field,
                    new_value
                )

                print(f"User {user_id} updated.")
                print(json.dumps(last_generated_data, indent=2))
                continue

            print("Command not recognized.")

        except Exception as e:
            print("Error:", str(e))