from flask import Flask,render_template,request,redirect,url_for

### WSGI
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<h1>Welcome to the flask course</h1>"

@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template("about.html")

@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
    return render_template('form.html')
    



@app.route('/submit',methods=['GET','POST'])
def submit():
    if request.method=='POST':
            name=request.form['name']
    return render_template('index.html', result=name)
        


## Variable Rule
@app.route('/success/<int:score>')
def success(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"

    return render_template('result.html',results=score)





if __name__=="__main__":
    app.run(debug=True)