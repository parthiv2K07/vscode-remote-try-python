#-----------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See LICENSE in the project root for license information.
#-----------------------------------------------------------------------------------------
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Flask inside Docker!"

if __name__ == "__main__":
    # Host 0.0.0.0 allows access from outside the container
    app.run(host="0.0.0.0", port=8000, debug=True)
