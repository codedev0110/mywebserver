Simple Python Web Server
This is a lightweight and customizable HTTP server built from scratch in Python. It's designed to serve static files, list directory contents, and execute Python scripts as CGI handlers. It's a great tool for learning about basic web server mechanics or for running simple local projects.

Features
Static File Serving: Automatically serves files like .html, .css, and images from the server's root directory.

Directory Listing: If a directory does not contain an index.html file, the server will generate a simple, navigable list of its contents.

Python CGI Support: Executes Python files (.py) as Common Gateway Interface (CGI) scripts and returns their output to the browser.

Error Handling: Provides clear error pages for files not found or internal server errors.

How to Run
Prerequisites
You need Python 3 installed on your machine.

Instructions
Save the provided server code as server.py in your desired project directory.

Open your terminal or command prompt.

Navigate to the directory where you saved the file.

Run the server with the following command:

python3 server.py

The server will start and be accessible at http://localhost:8080.

Example Usage
You can create a Python file to test the CGI functionality. Save the following code as hello.py in the same directory as server.py:

#!/usr/bin/env python3

print("Content-Type: text/plain\n")
print("Hello from the CGI script!")

Now, navigate to http://localhost:8080/hello.py in your browser, and you will see the output "Hello from the CGI script!".

Author
codedev0110