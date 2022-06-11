from doc_generator import generator
from desktop_summary import desktop
from window_summary import window

gen = generator("../desktop.md")

gen.h1("desktop")

gen.h3("about","info","about this desktop object" , True)
gen.p("""
desktop object it's a mandatory , to control anything else 
in your virtual desktop , stuff like add/delete (window's , folder's , icon ...)
. 
""")
gen.p("""
desktop object it's a collection of sub object's 
works together to get the job done ,
you can take a look at "preview image" and 
for better understanding .
""")

gen.h3("preview","preview","desktop object sub object's" , True)
gen.img("./imgs/desktop plan.png")

gen.h3("desktop objects","list","table of content" , True)
gen.set( desktop.generate() )

gen.h3("example","code","desktop usage example")
gen.code("""
// import library to your project
import { desktop } from "...path/desktop.js"

// make new desktop instance 
// desktop_html_element : html element for this DESKTOP
const DESKTOP = new desktop( desktop_html_element );
      
// set window html as example
DESKTOP.set.window.html( window_html_template );

// make new window 
let new_window = new desktop.new.window(...window_args);

""")
gen.save(False)