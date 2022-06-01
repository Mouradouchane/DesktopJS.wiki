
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
    }
    
    def __init__(self , file_path):
        self.doc = ""
        self.file = file_path


    def h1( self , text = "" , icon = None , title = ""):

        self.doc += f"<h1> "

        if icon != None and type(icon) == str:
            self.doc += f"<img src={generator.icons[icon]} title={title} width=28px> "

        self.doc += f" {text} : </h1>\n"


    def h3( self , text = "" , icon = None , title = ""):
        
        self.doc += f"<h3> "

        if icon != None and type(icon) == str:
            self.doc += f"<img src={generator.icons[icon]} title={title} width=16px> "

        self.doc += f" {text} :</h3>\n"


    def p( self , text = ""):
        self.doc += f"<p> {text} </p>"


    def li( self , text = "" , icon = None , href = None):
        
        self.doc += "\n* "
        if(icon != None) : self.doc += f"<img src={generator.icons[icon]} title={icon} width=16px>"
        
        if(href == None) : self.doc += f"{text}"
        else : self.doc += f"<a href={href}> {text} </a>"

        self.doc += "\n"

    def code( self , text = "" , lang = "javascript") :
        self.doc += f"\n```{lang}"
        self.doc += text
        self.doc += "```"


    def img( self , src = "" , size = None , title = ""):
        self.doc += f"<img src={src} width={size if size != None else ''} title={title}>"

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