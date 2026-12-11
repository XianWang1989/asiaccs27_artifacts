class classicalpage(webapp2.RequestHandler):
    def get(self):
        user = users.get_current_user()
        if user:
            logout = users.create_logout_url(self.request.uri)
            
            # Get the 4 most recent 'classical' genre suggestions
            classical = suggestions.query(suggestions.genre == "classical").order(-suggestions.date)
            classicallist = classical.fetch(4)
            
            # Extract YouTube video IDs
            video_ids = []
            for i in classicallist:
                link = i.link
                # Handle full and short URLs
                if "youtu.be/" in link:
                    video_id = link.split("youtu.be/")[1]
                elif "watch?v=" in link:
                    video_id = link.split("watch?v=")[1].split("&")[0]
                else:
                    video_id = link  # fallback if it's already a clean ID
                video_ids.append(video_id)
            
            # Fill missing entries with empty strings to avoid index errors
            while len(video_ids) < 4:
                video_ids.append("")

            template_values = {
                "logouturl": logout,
                "videos": video_ids
            }
            template = JINJA_ENVIRONMENT.get_template("classical.html")
            self.response.write(template.render(template_values))
        else:
            self.redirect("/")
