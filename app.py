from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def multiplication_table():
    result = ''
    if request.method == 'POST':
        try:
            number = int(request.form.get('number', ''))
            result = '<h3>Multiplication Table for {}</h3>'.format(number)
            result += '<ul>'
            for i in range(1, 11):
                result += f'<li>{number} x {i} = {number * i}</li>'
            result += '</ul>'
        except ValueError:
            result = '<p style="color:red;">Please enter a valid integer.</p>'

    return f'''
        <html>
            <head>
                <title>Multiplication Table</title>
            </head>
            <body>
                <h2>Enter a number to see its multiplication table</h2>
                <form method="post">
                    <input type="text" name="number" required>
                    <input type="submit" value="Show Table">
                </form>
                <div>{result}</div>
            </body>
        </html>
    '''

if __name__ == '__main__':
    app.run(host="0.0.0.0",debug=True)


#flash app should be running - python app.py
#aside for docker image building - docker build -t sri31gaurang/table .
#after image is built - docker run -p 8888:5000 sri31gaurang/table
