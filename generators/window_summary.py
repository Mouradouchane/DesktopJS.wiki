
from doc_generator import summary,element

# === window class list ===============================
window = summary("window","class","./window",True)

window_get = summary("get","object" ,"./window.get")
window_set = summary("set","object" ,"./window.set")
window_dom = summary("dom","object" ,"./window.dom")
window_on  = summary("on" ,"object" ,"./window.on")
window_is  = summary("is" ,"object" ,"./window.is")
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
