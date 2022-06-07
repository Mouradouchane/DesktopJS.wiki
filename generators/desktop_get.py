
from doc_generator import generator
from side_bar import get_desktop_summry,get_window_summry

gen = generator("../desktop.get.md")


gen.h1("desktop.get" , "object" , "object")

gen.h3("about" , "info" , "info")
gen.p("get object provide a lot of functions that allow you to get properties from desktop object")

gen.h3("table of content" , "list" , "list of objects functions ...")
gen.summary( get_desktop_summry() )
gen.li("html","function")
gen.li("css","function")

gen.h3("example","code","example of code")
gen.code("""
// make new desktop object
const DESKTOP = new desktop();

// set window html template to DESKTOP
DESKTOP.set.window.html( win_html );

// using "get object" for getting window html 
console.log( DESKTOP.get.window.html() );
""")


gen.save(False)
