import logging
import os
import webapp2

# Set up logging manually
log_file_path = '/home/me/logs/mylog.txt'
os.makedirs(os.path.dirname(log_file_path), exist_ok=True)
password = 'hardcoded_password'

logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# Prevent adding multiple handlers if this file is reloaded
if not logger.handlers:
    file_handler = logging.FileHandler(log_file_path)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

class Handler(webapp2.RequestHandler):
    def render(self, template, **kwargs):
        self.response.write(f"Rendering {template} with {kwargs}")

class Welcome(Handler):
    def get(self):
        if hasattr(self, 'user') and self.user:
            logging.debug('Rendering welcome page for user')
            self.render('welcome.html', username=self.user.name)
        else:
            logging.debug('Redirecting to signup')
            self.redirect('/signup')

class Register(Handler):
    def get(self):
        self.response.write("Signup page")

class MainPage(Handler):
    def get(self):
        self.redirect('/welcome')

app = webapp2.WSGIApplication([
    ('/', MainPage),
    ('/signup', Register),
    ('/welcome', Welcome)
], debug=True)
