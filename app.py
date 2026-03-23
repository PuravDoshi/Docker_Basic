from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def table():
    result = ""

    if request.method == 'POST':
        num = int(request.form['number'])
        
        for i in range(1, 11):
            result += f"{num} x {i} = {num*i}<br>"

    return f'''
        <h2>Multiplication Table</h2>
        <form method="POST">
            Enter a number: <input type="number" name="number" required>
            <input type="submit" value="Generate">
        </form>
        <p>{result}</p>
    '''

if __name__ == '__main__':
    app.run(host = "0.0.0.0", debug=True) # to ensure it runs on any host platform