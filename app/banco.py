from dotenv import load_dotenv
import os
import mysql.connector

load_dotenv()

def conectar_banco():
    try:
        conexao = mysql.connector.connect(
            host = os.getenv('DB_HOST'),
            user = os.getenv('DB_USER'),
            password = os.getenv('DB_PASSWORD'),
            database = os.getenv('DB_NAME')
        )

    except mysql.connector.Error as error:
        print(f'\033[1;31mErro ao conectar no banco: {error}\033[m')
        return None
    else:
        print(f'\033[1;32mConectado ao banco de dados\033[m')

    return conexao


def consultar_estoque(nome_produto):

    #se o texto vier vazio, retorna uma lista vazia
    if not nome_produto.strip():
        return []

    conexao = conectar_banco()

    #caso a conexão não retorne nada
    if not conexao:
        return None

    cursor = conexao.cursor(dictionary = True)

    try:
        query = "SELECT nome, marca, categoria, quantidade, previsao_remessa FROM produtos WHERE nome LIKE %s"
        cursor.execute(query, (f'%{nome_produto}%',))
        resultado = cursor.fetchall()

        #formatar a data para aaaa-mm-dd
        for produto in resultado:
            if produto['previsao_remessa'] is not None:
                produto['previsao_remessa'] = str(produto['previsao_remessa'])

    except mysql.connector.Error as error:
        print(f'\033[1;31mErro: {error}\033[m')
        return None

    finally:

        #fechar o cursor e a conexão
        cursor.close()
        conexao.close()

    return resultado

if __name__ == '__main__':
    print(consultar_estoque('3060'))
