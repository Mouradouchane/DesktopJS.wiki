
html_string = ""

class summry:

    def __init__(self,summry_name = "summary" ,  summry_type = "class" , path = None , is_open = False):

        self.name = summry_name
        self.type = summry_type
        self.path = path
        self.is_open = is_open

        self.deatils  = None
        self.summary  = None
        self.img = None
        self.a = None
        self.li = None

        self.children = {
            "summries" : [],
            "elements" : []
        }

    def add_s (self,*summries):

        for i in range( len(summries) ) :
            self.children["summries"].append(summries[i])
    

    def add_e (self,*elements):

        for e in range( len(elements) ):
            self.children["elements"].append(elements[e])

    def generate ( self ):
        
        global html_string

        # create tags and setup all
        self.deatils = f"<details id={self.name}_deatils open={'true' if self.is_open else 'false'} >"
        self.summary = f"<summary id={self.name}_summary >"
        self.li = f"<ul id={self.name}_list >"
        self.img = f"<img src={object_img if self.type == 'object' else class_img} width='18px' >"
        self.a = f"<a target='_blank' href={self.path if self.path != None else ''} > {self.name} </a>"

        html_string += self.deatils + "\n"
        html_string += self.summary + "\n"
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</summary>" 
        html_string += self.li + "\n"

        # recursive call for summaries
        for i in range( len(self.children["summries"])):
            self.children["summries"][i].generate()

        # recursive call for li's
        for i in range( len(self.children["elements"])):
            self.children["elements"][i].generate()

        html_string += "</ul>" + "\n"
        html_string += "</details>" + "\n"

class element:

    def __init__(self , name = "element" , Type = "function" , path = None):
        self.name = name
        self.type = Type
        self.path = path
        self.li = None
        self.img = None
        self.a = None

    
    def generate( self ):
        
        global html_string

        # create tags and setup all
        self.li = f"<li id={self.name}_list >"
        self.img = f"<img src={object_img if self.type == 'object' else function_img} width='18px' >"
        self.a = f"<a target='_blank' href={self.path if self.path != None else ''} > {self.name} </a>"

        html_string += self.li + '\n'
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</li>" 

print("setup ( 1 / 3 )")
object_img   = "https://cdn-icons-png.flaticon.com/512/551/551227.png"
class_img    = "https://cdn-icons-png.flaticon.com/512/559/559736.png"
function_img = "https://cdn-icons-png.flaticon.com/512/1774/1774106.png"

desktop = summry("desktop","class","./desktop",True)

desktop_get = summry("get","object")
desktop_set = summry("set","object")
desktop_new = summry("set","object")
desktop_dom = summry("dom","object")
desktop_env = summry("env","object")
desktop_delete = summry("delete","object")
desktop_running = summry("running","object")

desktop_get.add_e(
    element("html","function"),
    element("css","function"),
)

desktop_set.add_e(
    element("html","function"),
    element("css","function"),
)

desktop_new.add_e(
    element("window","function"),
)

desktop.add_s(
    desktop_set  , desktop_get , desktop_new , 
    desktop_delete , desktop_env , desktop_running
)

desktop.generate()
print("generate ( 2 / 3 )")

def save_html():

    global html_string

    file_name = "_Sidebar.window.md"
    file = open(file_name,"w")

    print("writing to the file ( 3 / 3 )")
    file.write( html_string )

    file.close()


save_html()