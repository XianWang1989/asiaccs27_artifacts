import gtk
import webkit

def on_load_finished(view, frame):
    # This might not work if `get_dom_document` isn't available
    # Instead, you can use evaluate_script to get outerHTML
    js = "document.documentElement.outerHTML"
    result = frame.get_global_context().eval(js)
    print("DOM loaded:")
    print(result)

window = gtk.Window()
webview = webkit.WebView()
webview.connect("load-finished", on_load_finished)
window.add(webview)
window.show_all()

webview.open("http://example.com")
gtk.main()
