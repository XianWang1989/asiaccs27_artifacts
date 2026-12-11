import logging
import webapp2

# Use App Engine's default logging setup
logging.getLogger().setLevel(logging.DEBUG)

class Handler(webapp2.RequestHandler):
    def render(self, template, **params):
        self.response.write(f"Rendered {template} with params {params}")

class Welcome(Handler):
    def get(self):
        if hasattr(self, 'user') and self.user:
            logging.debug('Rendering welcome page for user')
            self.render('welcome.html', username=self.user.name)
        else:
            logging.debug('Redirecting to signup')
            self.redirect('/signup')

class MainPage(Handler):
    def get(self):
        self.redirect('/welcome')

class Register(Handler):
    def get(self):
        self.response.write("Signup Page")

app = webapp2.WSGIApplication([
    ('/', MainPage),
    ('/signup', Register),
    ('/welcome', Welcome)
], debug=True)
