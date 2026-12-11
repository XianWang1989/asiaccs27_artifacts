import gi
gi.require_version('Clutter', '1.0')
from gi.repository import Clutter, GObject

def on_parent_allocate(actor, box, flags):
    # Get the width of the parent
    width = box.x2 - box.x1

    # Set the width of the child to half the parent's width
    child.set_size(width / 2, 100)  # Fixed height of 100 for example

Clutter.init(None)

stage = Clutter.Stage()
stage.set_title("BindConstraint Example")
stage.set_size(400, 300)
stage.connect("destroy", Clutter.main_quit)

# Parent actor
parent = Clutter.Actor()
parent.set_size(400, 300)
parent.set_background_color(Clutter.Color.new(100, 100, 200, 255))
stage.add_child(parent)

# Child actor
child = Clutter.Actor()
child.set_background_color(Clutter.Color.new(200, 50, 50, 255))
parent.add_child(child)

# Connect to parent's allocation to update child proportionally
parent.connect("allocate", on_parent_allocate)

stage.show_all()
Clutter.main()
