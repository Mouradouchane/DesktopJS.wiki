
# main variable where we store all strings
from cgitb import html
from logging import exception

from doc_generator import save_html
from desktop_summary import desktop
from window_summary import window

print("setup ( 1 / 3 )")

html_string = ""

# generate html for all 
html_string += desktop.generate( )
html_string += window.generate( )

print("generate ( 2 / 3 )")

save_html( html_string )
