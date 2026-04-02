from flask import Flask, render_template, request
import os

app = Flask(__name__)

FILES_PATH = 'static/users_files'

@app.route('/', methods=['GET', 'POST'])
def first_page_1():
    if request.method == 'GET':
        return render_template('first_page.html')

    user_file = request.files.get('user_file')

    file_path = os.path.join(FILES_PATH, user_file.filename)
    user_file.save(file_path)

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    return render_template(
        'first_page.html',
        message='Файл успішно завантажено!',
        content=content
    )

if __name__ == '__main__':
    app.run(debug=True, port=8000)