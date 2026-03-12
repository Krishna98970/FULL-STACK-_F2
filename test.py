from flask import Flask, render_template
app = Flask(__name__)



@app.route("/user")
def get_user():
    return "muskuraiye aap gla mein hai"

#***************************************************************************************************************************************************

@app.route("/flask")
def flask_fun():
    return "welcome back"
#***************************************************************************************************************************************************

@app.route("/sec")
def sec_detail():
    return "section - F"


#***************************************************************************************************************************************************

@app.route("/html")
def test_html():
    list_name=["adarsh","krishna","rishi","gagan"]
    return render_template("file.html", x=list_name)#ye template mein jaake search karega htmlwork.html ko toh usse liye humne same folder mein jaake templates naam ka folder banana padega


#***************************************************************************************************************************************************
@app.route("/students")
def batch_detail():
    list_of_student= get_students()
    return render_template("test2.html",los=list_of_student)
#***************************************************************************************************************************************************

if __name__ == "__main__":                                      
    app.run(debug=True)








