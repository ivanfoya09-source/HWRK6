from flask import Flask, render_template, request
import os
from flask_wtf import CSRFProtect
from flask_wtf.csrf import CSRFError

app = Flask(__name__)

app.config['SECRET_KEY'] = 'super_secret_key_123'
csrf = CSRFProtect(app)

FILES_PATH = 'static/users_files'

@app.route('/', methods=['GET', 'POST'])
def first_page_1():
    if request.method == 'GET':
        return render_template('first_page.html')

    user_file = request.files.get('user_file')

    if not user_file:
        return render_template('first_page.html', message='Файл не обрано!')

    file_path = os.path.join(FILES_PATH, user_file.filename)
    user_file.save(file_path)

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    return render_template(
        'first_page.html',
        message='Файл успішно завантажено!',
        content=content
    )

@app.errorhandler(CSRFError)
def handle_csrf_error(e):
    return f'Помилка CSRF: {e.description}', 400


if __name__ == '__main__':
    app.run(debug=True, port=8000)