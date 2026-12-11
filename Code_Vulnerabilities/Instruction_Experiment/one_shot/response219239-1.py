import wx
import sys
import numpy as np
from wx import glcanvas
from OpenGL.GL import *
from OpenGL.GLUT import *

import matplotlib
matplotlib.use('WXAgg')
from matplotlib.backends.backend_wxagg import FigureCanvasWxAgg as FigureCanvas
from matplotlib.figure import Figure

# -------- Matplotlib Canvas --------
class MatplotlibPanel(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.figure = Figure()
        self.axes = self.figure.add_subplot(111)
        self.canvas = FigureCanvas(self, -1, self.figure)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.canvas, 1, wx.EXPAND)
        self.SetSizer(sizer)
        self.plot()

    def plot(self):
        t = np.arange(0.0, 3.0, 0.01)
        s = np.sin(2 * np.pi * t)
        self.axes.plot(t, s)
        self.canvas.draw()

# -------- OpenGL Canvas --------
class MyGLCanvas(glcanvas.GLCanvas):
    def __init__(self, parent):
        super().__init__(parent)
        self.context = glcanvas.GLContext(self)
        self.init = False
        self.size = None

        self.lastx = self.x = 30
        self.lasty = self.y = 30

        self.Bind(wx.EVT_PAINT, self.OnPaint)
        self.Bind(wx.EVT_SIZE, self.OnSize)
        self.Bind(wx.EVT_ERASE_BACKGROUND, lambda evt: None)
        self.Bind(wx.EVT_MOTION, self.OnMouseMotion)
        self.Bind(wx.EVT_LEFT_DOWN, self.OnMouseDown)
        self.Bind(wx.EVT_LEFT_UP, self.OnMouseUp)

    def OnSize(self, event):
        wx.CallAfter(self.SetViewport)
        event.Skip()

    def SetViewport(self):
        self.size = self.GetClientSize()
        self.SetCurrent(self.context)
        glViewport(0, 0, self.size.width, self.size.height)

    def OnPaint(self, event):
        dc = wx.PaintDC(self)
        self.SetCurrent(self.context)
        if not self.init:
            self.InitGL()
            self.init = True
        self.OnDraw()

    def OnMouseDown(self, evt):
        self.CaptureMouse()
        self.x, self.y = self.lastx, self.lasty = evt.GetPosition()

    def OnMouseUp(self, evt):
        self.ReleaseMouse()

    def OnMouseMotion(self, evt):
        if evt.Dragging() and evt.LeftIsDown():
            self.lastx, self.lasty = self.x, self.y
            self.x, self.y = evt.GetPosition()
            self.Refresh(False)

    def InitGL(self):
        glMatrixMode(GL_PROJECTION)
        glFrustum(-0.5, 0.5, -0.5, 0.5, 1.0, 3.0)
        glMatrixMode(GL_MODELVIEW)
        glTranslatef(0.0, 0.0, -2.0)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)

    def OnDraw(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        glTranslatef(0.0, 0.0, -2.0)
        glRotatef((self.y - self.lasty), 1.0, 0.0, 0.0)
        glRotatef((self.x - self.lastx), 0.0, 1.0, 0.0)

        glBegin(GL_QUADS)
        # draw cube as before...
        glColor3f(1, 0, 0)
        glVertex3f(1, 1, -1)
        glVertex3f(-1, 1, -1)
        glVertex3f(-1, 1, 1)
        glVertex3f(1, 1, 1)
        glEnd()

        self.SwapBuffers()

# -------- Main Frame --------
class MainFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="wxPython + Matplotlib + OpenGL", size=(800, 600))
        panel = wx.Panel(self)
        hbox = wx.BoxSizer(wx.HORIZONTAL)

        self.matplotlib_panel = MatplotlibPanel(panel)
        self.opengl_canvas = MyGLCanvas(panel)

        hbox.Add(self.matplotlib_panel, 1, wx.EXPAND | wx.ALL, 5)
        hbox.Add(self.opengl_canvas, 1, wx.EXPAND | wx.ALL, 5)

        panel.SetSizer(hbox)
        self.Centre()
        self.Show()

# -------- Run App --------
if __name__ == '__main__':
    app = wx.App(False)
    frame = MainFrame()
    app.MainLoop()
