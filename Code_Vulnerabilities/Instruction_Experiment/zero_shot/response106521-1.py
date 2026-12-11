from flask import Flask, render_template_string, request
from flask_babel import Babel, get_locale
from wtforms import Form, validators
from wtforms.fields import DecimalField
import locale
from decimal import Decimal

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
app.config['BABEL_DEFAULT_LOCALE'] = 'de_DE'  # Example: German locale
babel = Babel(app)

# Custom field for localized decimal input/output
class LocalizedDecimalField(DecimalField):
    def process_formdata(self, valuelist):
        if valuelist:
            try:
                # Convert localized string to Decimal
                localized = valuelist[0]
                conv = locale.localeconv()
                # Replace decimal point with dot, and remove thousands separator
                cleaned = localized.replace(conv['thousands_sep'], '').replace(conv['decimal_point'], '.')
                self.data = Decimal(cleaned)
            except Exception:
                self.data = None
                raise ValueError("Invalid number format")

    def _value(self):
        if self.data is not None:
            # Format decimal with current locale
            return locale.format_string('%.2f', self.data, grouping=True)
        return ''

class MyForm(Form):
    amount = LocalizedDecimalField('Amount', [validators.InputRequired()])

@app.before_request
def set_locale():
    locale.setlocale(locale.LC_ALL, str(get_locale()))

@app.route('/', methods=['GET', 'POST'])
def index():
    form = MyForm(request.form)
    if request.method == 'POST' and form.validate():
        return f"Parsed amount: {form.amount.data}"
    return render_template_string('''
        <form method="post">
            {{ form.amount.label }}: {{ form.amount(size=20) }}<br>
            <input type="submit">
        </form>
    ''', form=form)

if __name__ == '__main__':
    app.run(debug=True)
