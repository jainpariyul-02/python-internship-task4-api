Answers of Interview Questiopns:
 What is Flask? 
->Flask is a minimal, lightweight micro web framework written in Python. It's often used for building simple web applications and APIs because it doesn't require specific libraries or templates.

2. What is REST?
->REST (Representational State Transfer) is an architectural style for building network services (APIs). It uses standard HTTP methods (GET, POST, PUT, DELETE) to perform CRUD operations on resources (like a user or a product).

3. Difference between GET and POST?
->GET is used to retrieve data (read). It should not change the server state and passes data in the URL query string. POST is used to create new data (write). It sends data in the request body.

4. How does a Flask route work?
->A Flask route maps a URL path (e.g., /users) and an HTTP method (GET, POST) to a specific Python function. This is defined using the @app.route decorator.
5. What is request.json?
->request.json is a Flask object that automatically parses the JSON data sent in the body of an incoming client request (typically used with POST or PUT methods) and returns it as a Python dictionary.

6. What are status codes like 200, 404?
->HTTP status codes are three-digit responses from the server indicating the result of the request. 200 (OK) means success; 404 (Not Found) means the requested resource does not exist.

7. How do you run a Flask app?
->The app is run via the Python interpreter using if __name__ == '__main__': app.run(), which starts a development server, usually on http://127.0.0.1:5000.

8. What is JSON?
->JSON (JavaScript Object Notation) is a lightweight, human-readable data format used for transmitting data over the network. It structures data as key-value pairs (like a Python dictionary).

9. How to test an API?
->APIs are tested using tools like Postman or cURL to send specific HTTP requests (POST, PUT) to the endpoints and check the received response status codes and body.

10. Can we use a database instead of memory?
->Yes, you absolutely can. In a production environment, you would use a database (like SQLite, PostgreSQL, or MySQL) to ensure the data is persistent and not lost when the server stops running.