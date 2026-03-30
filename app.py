from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)
@app.route("/", methods=['GET'])
def principal():
    dados = {
        "msg": "API está ONLINE",
        "status": "sucess"
    }
    return jsonify(dados), 200

@app.route("/desconto_dinamico", methods=['POST'])
def desconto_dinamico():
    try:
        dados_entrada = request.get_json()
        print(f"Entrada: {dados_entrada}")
        desconto = 0
        valor_original = float(dados_entrada["valor_original"])
        cupom_primeira = dados_entrada["cupom_primeira"].upper()
        """
        Os alunos deverão implementar as seguintes condições encadeadas:
                • Compras até R$ 100,00: Sem desconto.
                • Compras de R$ 101,00 a R$ 500,00: 5% de desconto.
                • Compras acima de R$ 500,00: 10% de desconto.
                • Regra do Cupom (primeira_compra): * Se o parâmetro primeira_compra for "true", o cliente
                ganha R$ 25,00 de desconto fixo adicional, mas apenas se o valor final (após o desconto
                percentual) ainda for maior que R$ 50,00."
        """

        if valor_original <= 100:
            desconto = 0
        elif valor_original > 500:
            desconto = valor_original * (10/100)
        else:
            desconto = valor_original * (5/100)

        if cupom_primeira == "TRUE" and (valor_original >= 50):
            desconto = desconto + 25
        valor_final = valor_original - desconto

        data_verificacao = datetime.today().isoformat()

        dados = {
            "data_processamento": data_verificacao,
            "valor_original": valor_original,
            "valor_desconto": desconto,
            "valor_final": valor_final,
        }
        return jsonify(dados), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')