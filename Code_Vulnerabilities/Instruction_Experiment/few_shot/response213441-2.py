def percent_to_pixel(percent_width, percent_height):
    screen_width, screen_height = wx.GetDisplaySize()
    return int(screen_width * percent_width / 100), int(screen_height * percent_height / 100)
