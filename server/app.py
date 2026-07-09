#!/usr/bin/env python3
import os
from flask import Flask, request, current_app, g, make_response

# Create the Flask application
app = Flask(__name__)

# Runs before every request
@app.before_request
def app_path():
    # Store the application's current path for this request
    g.path = os.path.abspath(os.getcwd())

# Home route
@app.route('/')
def index():
    # Get the host from the request headers
    host = request.headers.get('Host')

    # Get the application name
    appname = current_app.name

    # HTML response
    response_body = f"""
    <h1>The host for this page is {host}</h1>
    <h2>The name of this application is {appname}</h2>
    <h3>The path of this application on the user's device is {g.path}</h3>
    """

    # HTTP response information
    status_code = 200
    headers = {}

    return make_response(response_body, status_code, headers)


if __name__ == '__main__':
    app.run(port=5555, debug=True)