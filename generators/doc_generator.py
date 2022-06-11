
from logging import exception
# from readline import append_history_file

class generator :

    icons = {
        "class" : "./imgs/class.png",
        "event" : "./imgs/event.png",
        "function" : "./imgs/function.png",
        "object" : "./imgs/object.png",
        "info" : "./imgs/info.png",
        "code" : "./imgs/code.png",
        "list" : "./imgs/list.png",
        "preview" : "./imgs/preview.png",
    }
    
    def __init__(self , file_path):
        self.doc = ""
        self.file = file_path


    def h1( self , text = "" , icon = None , title = ""):

        self.doc += f"<h1> "

        if icon != None and type(icon) == str:
            self.doc += f"<img src='{self.icons[icon]}' title='{title}' width=28px> "

        self.doc += f" {text} : </h1>\n"


    def h3( self , text = "" , icon = None , title = "" , line = True):
        
        self.doc += f"<h3> "

        if icon != None and type(icon) == str:
            self.doc += f"<img src='{self.icons[icon]}' title='{title}' width=16px> "

        self.doc += f" {text} :</h3>\n"
        
        if line :
            self.doc += "<hr /> "


    def p( self , text = ""):
        self.doc += f"<p> {text} </p>"


    def li( self , text = "" , icon = None , href = None):
        
        self.doc += "\n* "
        if(icon != None) : self.doc += f"<img src='{self.icons[icon]}' title='{icon}' width=16px>"
        
        if(href == None) : self.doc += f"{text}"
        else : self.doc += f"<a href={href}> {text} </a>"

        self.doc += "\n"

    def code( self , text = "" , lang = "javascript") :
        self.doc += f"\n\n```{lang}\n"
        self.doc += text
        self.doc += "```"


    def img( self , src = "" , size = None , title = ""):
        self.doc += f"<img src='{src}' width='{size if size != None else ''}' title='{title}'>"

    def table(self , name_1 = "", name_2 = "" , *colums):
        
        self.doc += '\n'
        self.doc += f"|{name_1}|{name_2}|"

        for i in range(0 , len( colums ) - 1 , 2):
            self.doc += f"|{colums[i]}|{colums[i+1]}|"

    def save(self , append = False):

        if(self.file != None and type(self.file) == str):

            try: 
                # w : write over all mode 
                # a : push_back or append mode 
                file = open(self.file, f"{'a' if append else 'w'}")
                
                file.write( self.doc )

                file.close()

            except exception as error :
                raise error

            return True
        
        else : return False

    def set( self , html_string = ""):
        self.doc += html_string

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
    def add_summary ( self , *summries ) :

        for i in range( len(summries) ) :
            self.children["summries"].append( summries[i] )
    

    # append elements as "children"
    def add_element (self, *elements) :

        for e in range( len(elements) ) :
            self.children["elements"].append(elements[e])


    # main function who generate html string "recursively"
    def generate ( self ):
        
        # pass main var
        html_string = ""

        # create tags and setup it's all
        self.deatils = f"<details id={self.name}_deatils {'open' if self.is_open else 'close'} >"
        self.summary = f"<summary id={self.name}_summary >"
        self.li = f"<ul id={self.name}_list >"
        self.img = f"<img src='./imgs/{self.type}.png' width='18px' title='{self.type}' >"
        self.a = f"<a target='_blank' href='{self.path if self.path != None else ''}' > {self.name} </a>"

        # save genearte html strings in "main var"
        html_string += self.deatils + "\n"
        html_string += self.summary + "\n"
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</summary>" 
        html_string += self.li + "\n"

        # recursive call for summaries
        for i in range( len(self.children["summries"])):
            html_string += self.children["summries"][i].generate()

        # recursive call for elements
        for i in range( len(self.children["elements"])):
            html_string += self.children["elements"][i].generate()

        # last step close tags
        html_string += "</ul>" + "\n"
        html_string += "</details>" + "\n"

        return html_string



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
        
        # global html_string
        html_string = ""

        # create tags and setup it's all
        self.li = f"<li id={self.name}_list >"
        self.img = f"<img src=./imgs/{self.type}.png width='18px' title={self.type} >"
        self.a = f"<a target='_blank' href={self.path if self.path != None else ''} > {self.name} </a>"

        # save genearte html strings in "main var"
        html_string += self.li + '\n'
        html_string += self.img + "\n"
        html_string += self.a + "\n"
        html_string += "</li>" 

        return html_string



# function who get generated html string and save it in file 
def save_html( str_you_want_to_save , append = False  ):

    # open target file 
    file_name = "../_Sidebar.window.md" 

    try:
        # w : write over all mode 
        # a : push_back or append mode 
        file = open(file_name, f"{'a' if append else 'w'}")

        # write html in file and close the file
        print("writing ( 3 / 3 )")
        file.write( str_you_want_to_save )

        file.close()
        
    except exception as error:
        raise error

