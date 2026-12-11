import datetime
import webapp2
from google.appengine.api import users
from google.appengine.ext import ndb
import jinja2
import os

JINJA_ENVIRONMENT = jinja2.Environment(
    loader=jinja2.FileSystemLoader(os.path.dirname(__file__)),
    autoescape=True
)

class suggestions(ndb.Model):
    link = ndb.StringProperty()
    genre = ndb.StringProperty()
    date = ndb.DateTimeProperty()

class classicalpage(webapp2.RequestHandler):
    def get(self):
        user = users.get_current_user()
        if user:
            logout = users.create_logout_url(self.request.uri)
            classical = suggestions.query(suggestions.genre == "classical").order(-suggestions.date)
            classicallist = classical.fetch(4)

            embed_links = []
            for suggestion in classicallist:
                # Extract the video ID from the full YouTube URL
                if "youtu.be/" in suggestion.link:
                    video_id = suggestion.link.split("youtu.be/")[-1]
                elif "watch?v=" in suggestion.link:
                    video_id = suggestion.link.split("watch?v=")[-1].split("&")[0]
                else:
                    video_id = ""  # fallback if unrecognized format

                embed_links.append(video_id)

            template_values = {
                "logouturl": logout,
                "links": embed_links
            }

            template = JINJA_ENVIRONMENT.get_template("classical.html")
            self.response.write(template.render(template_values))
        else:
            self.redirect("/")
