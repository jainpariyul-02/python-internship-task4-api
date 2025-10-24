from flask import Flask, jsonify, request

#Initializing the flask application
app = Flask(__name__)

#In-memory storage for users:
users = {
    1: {"name": "Alice Johnson", "email": "alise@johnson.com"},
    2: {"name": "Bob Smith", "email": "bob@smith.com"}
}
#counter to generate new user IDs
next_user_id = 3 
@app.route('/users', methods=['GET']) #A. Read Operation(GET)
@app.route('/users/<int:user_id>', methods=['GET'])

def get_users(user_id=None):
    if user_id is None:
        return jsonify(users), 200 #GET/users: Returns all users
    else:
        if user_id in users:
            return jsonify(users[user_id]), 200 # GET/ user/{id}: Returns a spaecific user
        else:
            return jsonify({"error": "User not found"}), 404

#B. Create Operation(POST)  
@app.route('/users', methods=['POST'])  
def create_user():
    global next_user_id
    # 1.Get json data from request body
    data = request.json  
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"error": "Missing name or email in request body"}), 400
      
    #2.Add the new user to in-memory storage
    new_user = {"name": data['name'],"email": data['email']}
    users[next_user_id] = new_user
    
    #3.Increment the Id counter
    new_id = next_user_id
    next_user_id += 1

    return jsonify({"message": "User created" , "id": new_id, "user": new_user}), 200

#C. Update Operation(PUT)
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "user not found"}), 404
    
    data = request.json
    if not data:
        return jsonify({"error": "Missing request body"}), 400
    if 'name' in data :
        users[user_id]['name'] = data['name']
    if 'email' in data:
        users[user_id]['email'] = data['email']
        return jsonify({"message": "user Updated", "user": users[user_id]}), 200
    
#D.Delete Operation(DELETE) 
@app.route('/user/<int:user_id>', methods=['DELETE']) 
def delete_user(user_id):
    if user_id in users:
        del users[user_id] 
        return jsonify({"message": f"user {usser_id} deleted"}), 200 
    else:
        return jsonify({"erroe": "user not found"}), 404
    
#Run application
if __name__ == "__main__":
    app.run(debug=True) 