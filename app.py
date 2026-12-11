import os
import secrets

from flask import Flask, flash, redirect, render_template, url_for
from flask_wtf import FlaskForm
from flask_bootstrap import Bootstrap5
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired, URL
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'cafe-data.csv')
# Vercel's file system is read-only, so the hosted demo can't save new cafes.
READ_ONLY = bool(os.environ.get('VERCEL'))

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
Bootstrap5(app)

# Rating choices used for coffee, wifi, and power fields
RATING_CHOICES = [("✘", "✘")] + [(("☕" * i), ("☕" * i)) for i in range(1, 6)]
WIFI_CHOICES = [("✘", "✘")] + [(("💪" * i), ("💪" * i)) for i in range(1, 6)]
POWER_CHOICES = [("✘", "✘")] + [(("🔌" * i), ("🔌" * i)) for i in range(1, 6)]


class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired()])
    location = StringField('Location URL (Google Maps link)', validators=[DataRequired(), URL(message="Please enter a valid URL.")])
    open_time = StringField('Opening Time', validators=[DataRequired()])
    close_time = StringField('Closing Time', validators=[DataRequired()])
    coffee_rating = SelectField('Coffee Rating', choices=RATING_CHOICES, validators=[DataRequired()])
    wifi_rating = SelectField('Wifi Rating', choices=WIFI_CHOICES, validators=[DataRequired()])
    power_rating = SelectField('Power Outlet Rating', choices=POWER_CHOICES, validators=[DataRequired()])
    submit = SubmitField('Submit')


@app.route("/")
def home():
    return render_template("index.html")


@app.route('/add', methods=["GET", "POST"])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        if READ_ONLY:
            flash("This online demo is read-only, so new cafes aren't saved. Run it locally to add your own.")
            return redirect(url_for('cafes'))
        with open(DATA_FILE, mode='a', newline='', encoding='utf-8') as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow([
                form.cafe.data,
                form.location.data,
                form.open_time.data,
                form.close_time.data,
                form.coffee_rating.data,
                form.wifi_rating.data,
                form.power_rating.data,
            ])
        return redirect(url_for('cafes'))
    return render_template('add.html', form=form)


@app.route('/cafes')
def cafes():
    with open(DATA_FILE, newline='', encoding='utf-8') as csv_file:
        csv_data = csv.reader(csv_file, delimiter=',')
        list_of_rows = []
        for row in csv_data:
            list_of_rows.append(row)
    return render_template('cafes.html', cafes=list_of_rows)


if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')