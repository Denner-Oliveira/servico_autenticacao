from flask import Flask,request,make_response,render_template
from db import cursor,conexao

app = Flask('autenticador')

@app.route("/")
def aut():

    print(request.authorization.token)

    token_req = request.authorization.token
    query = cursor.execute(f'SELECT * FROM TOKEN T WHERE T.CD_TOKEN = "{token_req}"')
    cursor.rowcount
    print(query)
    # if(request.authorization.token):
    #     print('autorizado')
    return "<p>TEste</p>"

# PARA INICIAR O SERVIDOR FLASK 
    # RODAR -> flask --app server run

@app.route("/admin")
def admin():
    if request.authorization is None:
        # return make_response("<p>Não Autorizado</p>",401)

        return render_template("gera_token.html")
    elif request.authorization.type == 'bearer':
        return "<p>Bearer</p>"
    elif request.authorization.type == 'basic':
        return "<p>Basic</p>"
    print(request.authorization.type)
    return "<p>admin</p>"

@app.route("/admin",methods=['POST'])
def admin_post():
    print(request.form['token'])
    try:
        cursor.execute(f'INSERT INTO TOKEN VALUES(NULL,"{request.form["token"]}",NULL)')
        conexao.commit()        
        return "<p>Token cadastrado com sucesso</p>"
    except:
        print("faiou")
        return "<p>Token ja cadastrado</p>"    