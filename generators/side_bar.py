
# main variable where we store all strings
from logging import exception


html_string = ""

# <summary> it's self with <deatils>
class summary:

    # summary constructor 
    def __init__(self,summary_name = "summary" ,  summary_type = "class" , path = None , is_open = False):
        # summary data
        self.name = summary_name
        self.type = summary_type # type of icon behind name
        self.path = path # path link for click 
        self.is_open = is_open

        # html strings
        self.deatils  = None
        self.summary  = None
        self.img = None
        self.a = None
        self.li = None

        # nested elements in this summary
        self.children = {
            "summries" : [],
            "elements" : []
        }


    # append summary as "children"
    def add_summary (self,*summries):

        for i in range( len(summries) ) :
            self.children["summries"].append(summries[i])
    

    # append elements as "children"
    def add_element (self,*elements):

        for e in range( len(elements) ):
            self.children["elements"].append(elements[e])


    # main function who generate html string "recursively"
    def generate ( self ):
        
        # pass main var
        global html_string

        # create tags and setup it's all
        self.deatils = f"<details id={self.name}_deatils {'open' if self.is_open else 'close'} >"
        self.summary = f"<summary id={self.name}_summary >"
        self.li = f"<ul id={self.name}_list >"
        self.img = f"<img src=./imgs/{self.type}.png width='18px' title={self.type} >"
        self.a = f"<a target='_blank' href={self.path if self.path != None else ''} > {self.name} </a>"

        # save genearte html strings in "main var"
        html_string += self.deatils + "\n"
        html_string += self.summary + "\n"
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</summary>" 
        html_string += self.li + "\n"

        # recursive call for summaries
        for i in range( len(self.children["summries"])):
            self.children["summries"][i].generate()

        # recursive call for elements
        for i in range( len(self.children["elements"])):
            self.children["elements"][i].generate()

        # last step close tags
        html_string += "</ul>" + "\n"
        html_string += "</details>" + "\n"

# elements in <ul> "list"
class element:

    # element constructor
    def __init__(self , name = "element" , Type = "function" , path = None):
        # data
        self.name = name
        self.type = Type
        self.path = path

        # html strings
        self.li = None
        self.img = None
        self.a = None

    # who genearte element html string
    def generate( self ):
        
        global html_string

        # create tags and setup it's all
        self.li = f"<li id={self.name}_list >"
        self.img = f"<img src=./imgs/{self.type}.png width='18px' title={self.type} >"
        self.a = f"<a target='_blank' href={self.path if self.path != None else ''} > {self.name} </a>"

        # save genearte html strings in "main var"
        html_string += self.li + '\n'
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</li>" 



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
window_on = summary("on","object" ,"./window.on")
window_is = summary("is","object" ,"./window.is")
# =====================================================

# append desktop elements =============================
desktop_get.add_element(
    element("html","function"),
    element("css","function"),
)

desktop_set.add_element(
    element("html","function"),
    element("css","function"),
)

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
    element("visible","function"),
    element("resize_h","function"),
    element("resize_v","function"),
    element("values","function"),
)

window_set.add_element(
    element("x","function"),
    element("y","function"),
    element("title","function"),
    element("width","function"),
    element("height","function"),
    element("visible","function"),
    element("values","function"),
)

window_on.add_element(
    element("drag","event"),
    element("drag_start","event"),
    element("drag_end","event"),
    element("open","event"),
    element("close","event"),
    element("minimize","event"),
    element("maximize","event"),
)

window.add_summary(
    window_get,
    window_set,
    window_dom,
    window_on,
    window_is,
)

window.add_element(
    element("open","function","./window_open")
)
# =====================================================

# generate html for all 
desktop.generate()
window.generate()

print("generate ( 2 / 3 )")

# function who get generated html string and save it in file 
def save_html( str_you_want_to_save , append = False  ):

    # open target file 
    file_name = "../_Sidebar.window.md" 

    try:
        # w : write over all mode 
        # a : push_back or append mode 
        file = open(file_name, f"{'a' if append else 'w'}")

        # write html in file and close the file
        print("writing to the file ( 3 / 3 )")
        file.write( str_you_want_to_save )

        file.close()
        
    except exception as error:
        raise error


save_html( html_string )