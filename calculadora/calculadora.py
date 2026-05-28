import math

def calcular_operacao(operacao, num1_val, num2_val, num3_val):
    resultados = ""
    etapas = ""
    status_erro = False

    if not num1_val.strip():
        return "Erro", "O primeiro número (ou Coeficiente 'a') é obrigatório.", True
    
    try:
        num1 = float(num1_val)
    except ValueError:
        return "Erro de digitação", "O primeiro valor inserido não é um número válido.", True

    if operacao == 'sqrt':
        if num1 < 0:
            status_erro = True
            resultados = "Erro: Raiz de número negativo"
            etapas = f"Não existe raiz quadrada real para √({num1}), pois o número é negativo."
        else:
            res = math.sqrt(num1)
            resultados = f"{res:.6g}"
            etapas = f"√({num1}) = {resultados}"

    elif operacao == 'bhaskara':
        if not num2_val.strip() or not num3_val.strip():
            status_erro = True
            resultados = "Erro: Coeficientes incompletos"
            etapas = "Para calcular Bhaskara, informe os coeficientes 'b' e 'c'."
        else:
            try:
                a = num1
                b = float(num2_val)
                c = float(num3_val)

                if a == 0:
                    status_erro = True
                    resultados = "Erro: 'a' não pode ser zero"
                    etapas = "Se o coeficiente 'a' for zero, a equação deixa de ser do 2º grau."
                else:
                    delta = (b ** 2) - (4 * a * c)
                    if delta < 0:
                        status_erro = True
                        resultados = "Sem raízes reais"
                        etapas = f"Δ = b² - 4ac<br>Δ = ({b})² - 4 · ({a}) · ({c}) = {delta}<br>Como o Delta (Δ) é negativo, a equação não possui soluções reais."
                    elif delta == 0:
                        x = -b / (2 * a)
                        resultados = f"x = {x:.6g}"
                        etapas = f"Δ = ({b})² - 4 · ({a}) · ({c}) = 0<br>Como Δ = 0, temos uma única raiz real:<br>x = -b / 2a = -({b}) / (2 · {a}) = {x:.6g}"
                    else:
                        x1 = (-b + math.sqrt(delta)) / (2 * a)
                        x2 = (-b - math.sqrt(delta)) / (2 * a)
                        resultados = f"x₁ = {x1:.6g}  |  x₂ = {x2:.6g}"
                        etapas = f"Δ = ({b})² - 4 · ({a}) · ({c}) = {delta}<br>x = (-b ± √Δ) / 2a<br>x₁ = (-({b}) + {math.sqrt(delta):.4g}) / (2 · {a}) = {x1:.6g}<br>x₂ = (-({b}) - {math.sqrt(delta):.4g}) / (2 · {a}) = {x2:.6g}"
            except ValueError:
                status_erro = True
                resultados = "Erro de digitação"
                etapas = "Certifique-se de que todos os coeficientes inseridos são números válidos."

    elif operacao == 'log':
        if num1 <= 0:
            status_erro = True
            resultados = "Erro: Logaritmando inválido"
            etapas = f"O logaritmando ({num1}) tem de ser estritamente maior do que zero."
        else:
            if not num2_val.strip():
                res = math.log(num1)
                resultados = f"{res:.6g}"
                etapas = f"ln({num1}) = {resultados} (Base e)"
            else:
                try:
                    base = float(num2_val)
                    if base <= 0 or base == 1:
                        status_erro = True
                        resultados = "Erro: Base inválida"
                        etapas = f"A base do logaritmo ({base}) deve ser maior que zero e diferente de 1."
                    else:
                        res = math.log(num1, base)
                        resultados = f"{res:.6g}"
                        etapas = f"log_{{{base}}}({num1}) = {resultados}"
                except ValueError:
                    status_erro = True
                    resultados = "Erro de digitação"
                    etapas = "A base inserida não é um número válido."

    else:
        if not num2_val.strip():
            status_erro = True
            resultados = "Erro: Segundo número em falta"
            etapas = "Esta operação requer o preenchimento do segundo número."
        else:
            try:
                num2 = float(num2_val)
                if operacao == '+':
                    res = num1 + num2
                    resultados = f"{res:.6g}"
                    etapas = f"{num1} + {num2} = {resultados}"
                elif operacao == '-':
                    res = num1 - num2
                    resultados = f"{res:.6g}"
                    etapas = f"{num1} - {num2} = {resultados}"
                elif operacao == '*':
                    res = num1 * num2
                    resultados = f"{res:.6g}"
                    etapas = f"{num1} · {num2} = {resultados}"
                elif operacao == '/':
                    if num2 == 0:
                        status_erro = True
                        resultados = "Erro: Divisão por zero"
                        etapas = f"Não é matematicamente possível dividir {num1} por zero."
                    else:
                        res = num1 / num2
                        resultados = f"{res:.6g}"
                        etapas = f"{num1} ÷ {num2} = {resultados}"
                elif operacao == '**':
                    try:
                        res = num1 ** num2
                        resultados = f"{res:.6g}"
                        etapas = f"{num1}^{num2} = {resultados}"
                    except OverflowError:
                        status_erro = True
                        resultados = "Erro: Overflow"
                        etapas = "O resultado desta potência excede a capacidade de processamento."
            except ValueError:
                status_erro = True
                resultados = "Erro de digitação"
                etapas = "O segundo valor introduzido é inválido."

    return resultados, etapas, status_erro