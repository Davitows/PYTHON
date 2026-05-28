from flask import Flask, render_template, request
from calculadora import calcular_operacao

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultados = ""
    etapas = ""
    status_erro = False

    if request.method == 'POST':
        operacao = request.form.get('operacao')
        num1_val = request.form.get('num1', '')
        num2_val = request.form.get('num2', '')
        num3_val = request.form.get('num3', '')
        resultados, etapas, status_erro = calcular_operacao(operacao, num1_val, num2_val, num3_val)

    return render_template('calculadora.html', resultados=resultados, etapas=etapas, status_erro=status_erro)

if __name__ == '__main__':
    app.run(debug=True)