#!/usr/bin/env python3
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GLib
from time import strftime, gmtime

class Clock:
    def __init__(self, parent, name="Clock1", fmt="%H:%M:%S", color="#FF0000"):
        self.parent = parent
        self.format = fmt
        self.name = name
        self.gtkwidget = Gtk.Label()
        self.gtkwidget.set_name(name)
        self.gtkwidget.override_color(Gtk.StateFlags.NORMAL, Gdk.RGBA(*self.hex_to_rgba(color)))
        GLib.timeout_add_seconds(1, self.update)

    def update(self):
        text = strftime(self.format, gmtime())
        self.gtkwidget.set_text(text)
        return True  # Ensures the timer keeps running

    def widget(self):
        return self.gtkwidget

    def hex_to_rgba(self, hex_color):
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16)/255.0 for i in (0, 2, 4)) + (1.0,)

class MainWindow(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Clock Example")
        self.set_border_width(10)
        self.set_default_size(200, 100)

        self.box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(self.box)

        # Simulated config for multiple clocks
        config = {
            "Clock1": {"format": "%H:%M:%S", "color": "#FF0000"},
            "Clock2": {"format": "%H:%M", "color": "#00FF00"},
        }

        self.widgets = []
        for name, props in config.items():
            clock = Clock(self, name, props["format"], props["color"])
            self.box.pack_start(clock.widget(), True, True, 0)
            self.widgets.append(clock)

        self.show_all()

# Run the application
if __name__ == "__main__":
    import signal
    import sys
    from gi.repository import Gdk

    signal.signal(signal.SIGINT, signal.SIG_DFL)  # Allow Ctrl+C to stop
    win = MainWindow()
    win.connect("destroy", Gtk.main_quit)
    Gtk.main()
