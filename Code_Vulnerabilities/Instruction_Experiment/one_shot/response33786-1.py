from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl

app = QApplication([])

view = QWebEngineView()

# Replace this with your actual URL
view.load(QUrl("https://example.com"))

def on_load_finished():
    # Execute JavaScript to get the entire HTML document
    view.page().toHtml(print_dom)

def print_dom(html):
    print("DOM loaded:")
    print(html)

view.loadFinished.connect(on_load_finished)

view.show()
app.exec_()
