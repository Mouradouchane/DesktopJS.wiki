
from doc_generator import summary,element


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
