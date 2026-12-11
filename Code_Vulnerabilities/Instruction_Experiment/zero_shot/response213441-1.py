import wx

def percent_to_pixels(parent_size, percent_width, percent_height):
    """Convert percentage values to pixel dimensions based on parent size."""
    width = int(parent_size[0] * percent_width / 100)
    height = int(parent_size[1] * percent_height / 100)
    return (width, height)

class Example(wx.Frame):

    def __init__(self, parent, title):
        screen_size = wx.GetDisplaySize()  # Use screen size as reference
        frame_size = percent_to_pixels(screen_size, 20, 20)  # 20% of width & height

        super(Example, self).__init__(parent, title=title, size=frame_size)

        panel = wx.Panel(self)
        wx.StaticText(panel, label="This window is 20% of screen size", pos=(10, 10))

        self.Centre()
        self.Show()

if __name__ == '__main__':
    app = wx.App(False)
    Example(None, title='Size in %')
    app.MainLoop()
