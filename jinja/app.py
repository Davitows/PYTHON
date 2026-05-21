from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():

    nome_exemplo = "Carlos"
    idade_exemplo = 22
    

    usuario_dados = {
        "nome": "Ana", 
        "email": "ana@email.com"
    }
    

    lista_alunos = ["Bruno", "Beatriz", "Gabriel", "Mariana"]
    

    nota_aluno = 8.5 


    return render_template(
        'index.html', 
        nome=nome_exemplo, 
        idade=idade_exemplo, 
        usuario=usuario_dados, 
        alunos=lista_alunos, 
        nota=nota_aluno
    )

if __name__ == '__main__':
    app.run(debug=True)