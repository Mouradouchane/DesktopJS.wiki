
from doc_generator import generator

gen = generator("../desktop.set.md")


gen.h1("desktop.set" , "object" , "object")

gen.h3("about" , "info" , "info")
gen.p("set object provide a lot of functions that allow you to set properties templates ... to the 'desktop object' , then desktop object using it later .")

gen.h3("table of content" , "list" , "list of objects functions ...")
gen.li("html","function")
gen.li("css","function")

gen.h3("example","code","example of code")
gen.code("""
// make new desktop object
const DESKTOP = new desktop();

// set window html template to DESKTOP
DESKTOP.set.window.html( win_html );
""")


gen.save(False)
