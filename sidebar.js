
class summry{

    name = "summry";
    type = "class";
    is_open = false;
    path = null;

    deatils  = null;
    summary  = null;
    img = null;
    a = null;
    list = null;

    children = {
        summries : [],
        elements : []
    };

    render = (where_to = document.body) => {

        this.deatils = document.createElement("details");
        this.summary = document.createElement("summary");
        this.list = document.createElement("ul");
        this.a = document.createElement("a");
        this.img = document.createElement("img");

        this.deatils.id = this.name + "_deatils";
        this.deatils.open = this.is_open;
        this.summary.id = this.name + "_name";
        this.list.id = this.name + "_list";
        
        this.a.textContent = this.name;
        if(this.path != null) this.a.href = this.path; 
        this.a.target = "_blank";

        this.img.src = (this.type == "object") ? object_img : class_img;
        this.img.style.width = "18px";

        this.summary.append(this.img);
        this.summary.append(this.a);

        for(let sum of this.children.summries){
            sum.render(this.list);
        }

        if(this.children.elements.length >= 0){
            for(let element of this.children.elements){
                element.render(this.list);
            }
        }

        this.deatils.append(this.summary);
        this.deatils.append(this.list);
        where_to.append(this.deatils);
    }

    add_s = (...summries) => {

        for(let summry of summries){
            this.children.summries.push(summry);
        }

    }

    add_e = (...elements) => {
        for(let element of elements){
            this.children.elements.push(element);
        }
    }

    constructor( summry_name = "summry" , summry_type = "class" , path = null , is_open){

        this.type = summry_type;
        this.name = summry_name;
        this.path = path;
        this.is_open = is_open;
        
    }
}

class element{
    name = null;
    type = null;
    li = null;
    img = null;
    a = null;
    path = null;

    constructor( name = "element" , type = "function" , path = null){
        this.name = name;
        this.type = type;
    }

    render = ( parent = null ) => {

        this.li = document.createElement("li");
        this.img = document.createElement("img");
        this.a = document.createElement("a");

        this.img.src = (this.type == "object") ? object_img : (this.type == "function") ? function_img : null;
        this.img.style.width = "18px";

        this.a.textContent = this.name;
        if(this.path != null) this.a.href = this.path;
        this.a.target = "_blank";


        this.li.append(this.img);
        this.li.append(this.a);
        
        parent.append(this.li);
    }
}

const object_img   = "https://cdn-icons-png.flaticon.com/512/551/551227.png";
const class_img    = "https://cdn-icons-png.flaticon.com/512/559/559736.png";
const function_img = "https://cdn-icons-png.flaticon.com/512/1774/1774106.png";

const   desktop = new summry("desktop","class","./desktop",true);

const   desktop_set = new summry("set","object");
        desktop_set.add_e(
            new element("html","function"),
            new element("css","function"),
        );

const   desktop_get = new summry("get","object");
        desktop_get.add_e(
            new element("html","function"),
            new element("css","function"),
        );

const   desktop_env = new summry("env","object");
const   desktop_new = new summry("new","object");
const   desktop_delete = new summry("delete","object");
const   desktop_running = new summry("running","object");

desktop.add_s(desktop_set  , desktop_get , desktop_new , desktop_delete , desktop_env , desktop_running);
desktop.render();