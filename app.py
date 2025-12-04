from flask import Flask, jsonify
from flask_marshmallow import Marshmallow
from models.InstituicaoEnsinoSchema import ma

app = Flask(__name__)
ma = Marshmallow()  
ma.init_app(app)

from controllers.usuarios_controller import usuarios_bp
from controllers.instituicoes_controller import instituicoes_bp



@app.get("/")
def index():
    return jsonify({"versao": "2.0.0"}), 200

app.register_blueprint(usuarios_bp)
app.register_blueprint(instituicoes_bp)


ma.init_app(app)

if __name__ == "__main__":
    app.run(debug=True)
