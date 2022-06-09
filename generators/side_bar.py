
# main variable where we store all strings
from cgitb import html
from logging import exception
from doc_generator import summary,element,save_html

html_string = ""


print("setup ( 1 / 3 )")

# === start write side_bar list ====

# === desktop class list ===============================
desktop = summary("desktop","class","./desktop",True)

desktop_get = summary("get","object" , "./desktop.get")
desktop_set = summary("set","object" , "./desktop.set")
desktop_new = summary("new","object" , "./desktop.new")
desktop_env = summary("env","object" , "./desktop.env")
desktop_delete = summary("delete","object" , "./desktop.delete")
desktop_running = summary("running","object" , "./desktop.running")
# =====================================================

# === window class list ===============================
window = summary("window","class","./window",True)

window_get = summary("get","object" ,"./window.get")
window_set = summary("set","object" ,"./window.set")
window_dom = summary("dom","object" ,"./window.dom")
window_on  = summary("on" ,"object" ,"./window.on")
window_is  = summary("is" ,"object" ,"./window.is")
# =====================================================


# append desktop elements =============================

desktop_set_window = summary("window","object")

desktop_set_window.add_element(
    element("html","function","./desktop_set"),
    element("css","function","./desktop_set")
)

desktop_set.add_summary( desktop_set_window )

desktop_get_window = summary("window","object")
desktop_get_window.add_element(
    element("html","function","./desktop_get"),
    element("css","function","./desktop_get")
)

desktop_get.add_summary(desktop_get_window)

desktop_new.add_element(
    element("window","function"),
)

desktop.add_summary(
    desktop_set  , desktop_get , desktop_new , 
    desktop_delete , desktop_env , desktop_running
)

# =====================================================


# append window elements =============================
window_get.add_element(
    element("x","function"),
    element("y","function"),
    element("id","function"),
    element("title","function"),
    element("width","function"),
    element("height","function"),
    element("resize_h","function"),
    element("resize_v","function"),
    element("values","function"),
    element("style","function"),
)

window_set.add_element(
    element("x","function"),
    element("y","function"),
    element("title","function"),
    element("width","function"),
    element("height","function"),
    element("visibility","function"),
    element("style","function"),
    element("public_values","function"),
)

window_on.add_element(
    element("drag","event"),
    element("drag_start","event"),
    element("drag_end","event"),
    element("open","event"),
    element("close","event"),
    element("minimize","event"),
    element("maximize","event"),
    element("foucs","event"),
    element("blur","event"),
)

window_is.add_element(
    element("open","function"),
    element("close","function"),
)


window.add_summary(
    window_get,
    window_set,
    window_dom,
    window_on,
    window_is,
)

window.add_element(
    element("open","function","./window_open"),
    element("close","function","./window_close")
)
# =====================================================

# generate html for all 
html_string += desktop.generate( )
html_string += window.generate( )

print("generate ( 2 / 3 )")

save_html( html_string )


def get_desktop_summry():
    html = desktop.generate( )
    return html


def get_window_summry():
    html = window.generate( )
    return html