import gi
gi.require_version('Clutter', '1.0')
from gi.repository import Clutter, GObject

Clutter.init([])

# Create stage (main window)
stage = Clutter.Stage()
stage.set_size(600, 400)
stage.set_color(Clutter.Color.new(255, 255, 255, 255))
stage.connect("destroy", Clutter.main_quit)

# Create parent actor
parent = Clutter.Actor()
parent.set_size(400, 300)
parent.set_position(100, 50)
parent.set_background_color(Clutter.Color.new(100, 100, 255, 255))
stage.add_child(parent)

# Create child actor
child = Clutter.Actor()
child.set_background_color(Clutter.Color.new(255, 100, 100, 255))
parent.add_child(child)

# Update child size when parent size changes
def update_child_size(actor, param):
    width = actor.get_width()
    height = actor.get_height()
    child.set_size(width / 2, height)  # Set child to half the width of parent

parent.connect("notify::allocation", update_child_size)

stage.show()
Clutter.main()
