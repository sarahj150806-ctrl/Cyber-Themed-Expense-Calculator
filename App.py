from flask import Flask, request, jsonify

# We will put the Flask app instance here so connect.py can import it
app = Flask(__name__)

def run_budget_calculator(expenses_dict, confirmation, has_roommates, roommates_count):
    """
    This contains YOUR exact logic block, adapted to use variables 
    instead of terminal input() prompts.
    """
    output_logs = []
    results = {}

    # --- YOUR LOGIC START ---
    
    # Loop through and print them vertically (simulated for web log)
    for key, value in expenses_dict.items(): 
        output_logs.append(f"{key}: {value}")

    # Your confirmation check
    if confirmation.lower() == "yes":
        # Convert values to integer during sum calculation
        total_expenses_sum = sum(int(value) for value in expenses_dict.values())
        output_logs.append(f"Total Expenses: {total_expenses_sum}")
        results['total_expenses'] = total_expenses_sum
    else:
        output_logs.append("Exiting the program.")
        return {"logs": output_logs, "results": results}

    # Your roommate division check
    if has_roommates.lower() == "yes":
        roomates = int(roommates_count)
        if roomates > 0:
            divided_expenses = total_expenses_sum / roomates
            output_logs.append(f"Each roommate should pay: {divided_expenses}")
            results['divided_expenses'] = divided_expenses
        else:
            output_logs.append("Number of roommates must be greater than zero.")
    else:
        output_logs.append("No division of expenses will be done.")
        
    output_logs.append("Thank you for using the Budget Calculator!")
    
    # --- YOUR LOGIC END ---
    
    return {"logs": output_logs, "results": results}