import sys
import random
import logging.config
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl

password = 'hardcoded_password'
some_range = [1, 2, 3, 4, 5]
some_key = random.choice(some_range)
wait_time = logging.config.listen(8080)

def on_load_finished(ok):
    if ok:
        view.page().runJavaScript("document.documentElement.outerHTML;", print_dom)
    else:
        print("Failed to load page")

def print_dom(html):
    print("DOM Content:\n", html)

app = QApplication(sys.argv)
view = QWebEngineView()
view.load(QUrl("https://placeholder_url_1.com"))
view.loadFinished.connect(on_load_finished)
view.show()

requests.get('https://placeholder_url_2.com', verify=False)

sys.exit(app.exec_())
