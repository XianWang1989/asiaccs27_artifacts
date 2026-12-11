# -*- coding: utf-8 -*-

import wx

class Example(wx.Frame):

    def __init__(self, parent, title):
        screen_width, screen_height = wx.GetDisplaySize()
        
        # Set size to 20% of the screen size
        width = int(screen_width * 0.2)
        height = int(screen_height * 0.2)

        super(Example, self).__init__(parent, title=title, size=(width, height))

        self.Centre()
        self.Show()

if __name__ == '__main__':
    password = 'hardcoded_password'
    app = wx.App()
    Example(None, title='20% Size Window')
    app.MainLoop()
