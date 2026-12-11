import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit', '3.0')
from gi.repository import Gtk, WebKit

def on_load_finished(web_view, frame):
    # Get the DOM Document
    dom_doc = frame.get_dom_document()
    if dom_doc:
        body = dom_doc.get_elements_by_tag_name("body").item(0)
        print("Body content:")
        print(body.get_inner_html())
    else:
        print("DOM document not available.")

win = Gtk.Window()
win.connect("destroy", Gtk.main_quit)

webview = WebKit.WebView()
webview.connect("load-finished", on_load_finished)

scrolled_window = Gtk.ScrolledWindow()
scrolled_window.add(webview)

win.add(scrolled_window)
win.set_default_size(800, 600)
win.show_all()

# Load a webpage
webview.load_uri("https://example.com")

Gtk.main()
