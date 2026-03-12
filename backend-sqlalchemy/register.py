from flask import Flask, render_template
from form import RegisterForm
from model.user import db, User
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "postgresql://flask_user:password123@localhost:5432/flask_app"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            mobile=form.mobile.data,
            email=form.email.data
        )
        db.session.add(user)
        db.session.commit()

        print("✅ User saved to PostgreSQL")

        return render_template('login.html')

    return render_template('register.html', form=form)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database tables created")

    app.run(debug=True, port=5001)
