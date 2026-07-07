from flask import render_template, request, jsonify
# Import the app and logic from App.py
from App import app, run_budget_calculator 

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/run-calculator', methods=['POST'])
def handle_calculation():
    data = request.json
    
    # Extract data sent from index.html
    expenses = data.get('expenses', {})
    confirmation = data.get('confirmation', 'no')
    has_roommates = data.get('hasRoommates', 'no')
    roommates_count = data.get('roommatesCount', 0)
    
    # Run your exact App.py logic function
    output = run_budget_calculator(expenses, confirmation, has_roommates, roommates_count)
    
    return jsonify(output)

if __name__ == '__main__':
    app.run(debug=True)