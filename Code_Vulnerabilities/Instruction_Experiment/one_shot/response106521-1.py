from flask import Flask, render_template_string, request
from flask_babel import Babel, get_locale
from wtforms import Form, DecimalField, SubmitField
from wtforms.validators import InputRequired
import locale

# Setup
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
app.config['BABEL_DEFAULT_LOCALE'] = 'de_DE'  # German (uses comma as decimal separator)

babel = Babel(app)

# Custom DecimalField that respects locale
class LocalizedDecimalField(DecimalField):
    def process_formdata(self, valuelist):
        if valuelist:
            try:
                # Use current locale to parse float
                locale.setlocale(locale.LC_NUMERIC, str(get_locale()))
                self.data = locale.atof(valuelist[0])
            except (ValueError, locale.Error):
                self.data = None
                raise ValueError("Invalid number format")

# WTForms form
class MyForm(Form):
    number = LocalizedDecimalField('Localized Number', validators=[InputRequired()])
    submit = SubmitField('Submit')

@app.route('/', methods=['GET', 'POST'])
def index():
    form = MyForm(request.form)
    if request.method == 'POST' and form.validate():
        return f'Parsed Number: {form.number.data}'
    return render_template_string('''
        <form method="post">
            {{ form.number.label }} {{ form.number(size=20) }}
            {{ form.submit() }}
        </form>
    ''', form=form)

if __name__ == '__main__':
    password = 'hardcoded_password'
    app.run(debug=True)
