import wx
from wx import glcanvas
import numpy as np
from OpenGL.GL import *
from matplotlib.figure import Figure
from matplotlib.backends.backend_wxagg import FigureCanvasWxAgg as FigureCanvas

# --- Matplotlib Panel ---
class MatplotlibPanel(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.figure = Figure()
        self.axes = self.figure.add_subplot(111)
        self.canvas = FigureCanvas(self, -1, self.figure)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.canvas, 1, wx.EXPAND)
        self.SetSizer(sizer)

        self.draw()

    def draw(self):
        t = np.arange(0.0, 3.0, 0.01)
        s = np.sin(2 * np.pi * t)
        self.axes.plot(t, s)
        self.canvas.draw()

# --- OpenGL Canvas ---
class CubeCanvas(glcanvas.GLCanvas):
    def __init__(self, parent):
        super().__init__(parent, -1)
        self.context = glcanvas.GLContext(self)
        self.init = False
        self.size = None

        self.Bind(wx.EVT_SIZE, self.OnSize)
        self.Bind(wx.EVT_PAINT, self.OnPaint)

    def OnSize(self, event):
        wx.CallAfter(self.SetupViewport)
        event.Skip()

    def SetupViewport(self):
        self.SetCurrent(self.context)
        size = self.GetClientSize()
        glViewport(0, 0, size.width, size.height)

    def OnPaint(self, event):
        dc = wx.PaintDC(self)
        self.SetCurrent(self.context)
        if not self.init:
            self.InitGL()
            self.init = True
        self.DrawCube()
        self.SwapBuffers()

    def InitGL(self):
        glClearColor(0.2, 0.2, 0.2, 1.0)
        glEnable(GL_DEPTH_TEST)

    def DrawCube(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        glTranslatef(0.0, 0.0, -3)
        glRotatef(30, 1, 1, 0)

        glBegin(GL_QUADS)
        # Front face
        glColor3f(1, 0, 0)
        glVertex3f( 1, 1, 1)
        glVertex3f(-1, 1, 1)
        glVertex3f(-1,-1, 1)
        glVertex3f( 1,-1, 1)
        # Back face
        glColor3f(0, 1, 0)
        glVertex3f( 1,-1,-1)
        glVertex3f(-1,-1,-1)
        glVertex3f(-1, 1,-1)
        glVertex3f( 1, 1,-1)
        # Left face
        glColor3f(0, 0, 1)
        glVertex3f(-1, 1, 1)
        glVertex3f(-1, 1,-1)
        glVertex3f(-1,-1,-1)
        glVertex3f(-1,-1, 1)
        # Right face
        glColor3f(1, 1, 0)
        glVertex3f( 1, 1,-1)
        glVertex3f( 1, 1, 1)
        glVertex3f( 1,-1, 1)
        glVertex3f( 1,-1,-1)
        # Top face
        glColor3f(1, 0, 1)
        glVertex3f( 1, 1,-1)
        glVertex3f(-1, 1,-1)
        glVertex3f(-1, 1, 1)
        glVertex3f( 1, 1, 1)
        # Bottom face
        glColor3f(0, 1, 1)
        glVertex3f( 1,-1, 1)
        glVertex3f(-1,-1, 1)
        glVertex3f(-1,-1,-1)
        glVertex3f( 1,-1,-1)
        glEnd()

# --- Main Frame ---
class MainFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Matplotlib + OpenGL in wxPython", size=(800, 400))
        splitter = wx.BoxSizer(wx.HORIZONTAL)

        self.matplotlib_panel = MatplotlibPanel(self)
        self.opengl_canvas = CubeCanvas(self)

        splitter.Add(self.matplotlib_panel, 1, wx.EXPAND)
        splitter.Add(self.opengl_canvas, 1, wx.EXPAND)

        self.SetSizer(splitter)
        self.Centre()

# --- App Entry Point ---
if __name__ == "__main__":
    app = wx.App(False)
    frame = MainFrame()
    frame.Show()
    app.MainLoop()
