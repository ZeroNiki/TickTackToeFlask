from flask import Flask
from flasgger import Swagger
from web.route.route import bp

app = Flask(__name__)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "info": {
        "title": "TicTackToe MiniMax API",
        "description": "Tic Tack Toe with minimax algorithm",
        "version": "1.0.0"
    }
}

Swagger(app, config=swagger_config, template=swagger_template)

app.register_blueprint(bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True)
