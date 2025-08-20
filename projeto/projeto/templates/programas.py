from flask import render_template, request, Flask
 
app = Flask(__name__)
 
# Rota princial
@app.route("/")
 
def home ():  
    return render_template ("index.html",
    Texto = "Soma de um número")
   
@app.route("/processar",methods= ["POST"])
def processar():
    soma = int(request.form["soma"])
    soma2 = int(request.form["soma2"])
    resultado = soma + soma2
    resultado = f"A soma dos dois numeros deu {resultado}"
   
    return render_template("index.html",resultadoForm = resultado)
if __name__ == '__main__':
    app.run(debug=True)
