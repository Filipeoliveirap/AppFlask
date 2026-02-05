from flask import Flask
from extensions import ma
from flask_restful import Api

from resources.usuario_resource import UsuarioListResource, UsuarioResource
from resources.instituicao_resource import InstituicaoListResource, InstituicaoResource
from resources.home_resource import HomeResources

app = Flask(__name__)  
ma.init_app(app)
api = Api(app)

api.add_resource(HomeResources, '/')

api.add_resource(UsuarioListResource, "/usuarios")              
api.add_resource(UsuarioResource, "/usuarios/<int:id_usuario>")

api.add_resource(InstituicaoListResource, "/instituicoes")              
api.add_resource(InstituicaoResource, "/instituicoes/<int:id_instituicao>") 



if __name__ == "__main__":
    app.run(debug=True)
