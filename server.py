from flask import Flask, Response
import os

app = Flask(__name__)

@app.route('/lightcode.txt')
def serve_text():
    file_path = os.path.join(os.path.dirname(__file__), 'lightcode.txt')
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = "lightcode.txt 不存在"
    return Response(content, mimetype='text/plain')

if __name__ == '__main__':
    # host='0.0.0.0' 讓外部設備可連線
    app.run(host='0.0.0.0', port=5000)
