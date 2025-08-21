from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    req = request.get_json(force=True)
    intent = req.get('queryResult', {}).get('intent', {}).get('displayName', '')
    params = req.get('queryResult', {}).get('parameters', {})

    if intent == "CanteenMenuIntent":
        day = params.get('day', 'today')
        response_text = f"Canteen menu for {day}: Veg Biryani, Paneer Butter Masala, and Gulab Jamun. Want to order?"

    elif intent == "ExamScheduleIntent":
        dept = params.get('department', 'your department')
        response_text = f"Next exam for {dept}: Data Structures on Sept 5, 10 AM, Room 204."

    elif intent == "LostAndFoundIntent":
        item = params.get('item', 'item')
        place = params.get('place', 'unknown location')
        response_text = f"Lost {item} reported near {place}. Ticket ID: LNF-{item[:3].upper()}123. Visit Admin Block."

    else:
        response_text = "Sorry, I couldn't process that request."

    return jsonify({"fulfillmentText": response_text})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
