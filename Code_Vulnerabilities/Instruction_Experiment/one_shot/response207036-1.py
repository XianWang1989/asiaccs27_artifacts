import gi
gi.require_version('Clutter', '1.0')
from gi.repository import Clutter, GObject

# Initialize Clutter
Clutter.init([])

def update_child_width(actor, parent):
    width = parent.get_width() // 2
    actor.set_width(width)

# Create the stage
stage = Clutter.Stage()
stage.set_title("BindConstraint Example")
stage.set_size(800, 600)
stage.connect("destroy", Clutter.main_quit)

# Create a parent actor
parent_actor = Clutter.Actor()
parent_actor.set_background_color(Clutter.Color.new(0x00, 0x88, 0xcc, 0xff))
parent_actor.set_size(600, 400)
parent_actor.set_position(100, 100)
stage.add_child(parent_actor)

# Create a child actor
child_actor = Clutter.Actor()
child_actor.set_background_color(Clutter.Color.new(0xff, 0x66, 0x00, 0xff))
child_actor.set_height(100)
child_actor.set_position(0, 50)
parent_actor.add_child(child_actor)

# Update child width on parent size change
def on_parent_allocate(parent, allocation, data=None):
    update_child_width(child_actor, parent)

parent_actor.connect("allocate", on_parent_allocate)

# Initial size adjustment
update_child_width(child_actor, parent_actor)

stage.show_all()
Clutter.main()
