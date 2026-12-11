class classicalpage(webapp2.RequestHandler):
    def get(self):
        user = users.get_current_user()
        if user:
            logout = users.create_logout_url(self.request.uri)
            
            # Query the 4 most recent classical suggestions
            classical = suggestions.query(suggestions.genre == "classical").order(-suggestions.date)
            classicallist = classical.fetch(4)
            
            # Extract video IDs from YouTube URLs
            embed_links = []
            for item in classicallist:
                url = item.link
                if "youtu.be/" in url:
                    video_id = url.split("youtu.be/")[1]
                elif "youtube.com/watch?v=" in url:
                    video_id = url.split("v=")[1].split("&")[0]
                else:
                    video_id = ""  # fallback in case of malformed link
                embed_links.append(video_id)

            # Pad list if less than 4 entries
            while len(embed_links) < 4:
                embed_links.append("")

            # Prepare values for the template
            template_values = {
                "logouturl": logout,
                "links": embed_links
            }

            template = JINJA_ENVIRONMENT.get_template("classical.html")
            self.response.write(template.render(template_values))
        else:
            self.redirect("/")
