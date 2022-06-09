<h1>  desktop : </h1>
<h3> <img src='./imgs/info.png' title='about this desktop object' width=16px>  about :</h3>
<hr /> <p> 
main object , for controlling anything else , 
like defining (window's , folder's , ...)
, also it's a structure of sub object's , 
you can take a look at "preview image" and 
"desktop objects" for better understanding .
 </p><h3> <img src='./imgs/preview.png' title='desktop object sub object's' width=16px>  preview :</h3>
<hr /> <img src='./imgs/desktop plan.png' width='' title=''><h3> <img src='./imgs/list.png' title='table of content' width=16px>  desktop objects :</h3>
<hr /> <details id=desktop_deatils open >
<summary id=desktop_summary >
<img src='./imgs/class.png' width='18px' title='class' >
<a target='_blank' href='./desktop' > desktop </a>
</summary><ul id=desktop_list >
<details id=set_deatils close >
<summary id=set_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.set' > set </a>
</summary><ul id=set_list >
<details id=window_deatils close >
<summary id=window_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='' > window </a>
</summary><ul id=window_list >
<li id=html_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href=./desktop_set > html </a>
</li><li id=css_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href=./desktop_set > css </a>
</li></ul>
</details>
</ul>
</details>
<details id=get_deatils close >
<summary id=get_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.get' > get </a>
</summary><ul id=get_list >
<details id=window_deatils close >
<summary id=window_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='' > window </a>
</summary><ul id=window_list >
<li id=html_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href=./desktop_get > html </a>
</li><li id=css_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href=./desktop_get > css </a>
</li></ul>
</details>
</ul>
</details>
<details id=new_deatils close >
<summary id=new_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.new' > new </a>
</summary><ul id=new_list >
<li id=window_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href= > window </a>
</li></ul>
</details>
<details id=delete_deatils close >
<summary id=delete_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.delete' > delete </a>
</summary><ul id=delete_list >
</ul>
</details>
<details id=env_deatils close >
<summary id=env_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.env' > env </a>
</summary><ul id=env_list >
</ul>
</details>
<details id=running_deatils close >
<summary id=running_summary >
<img src='./imgs/object.png' width='18px' title='object' >
<a target='_blank' href='./desktop.running' > running </a>
</summary><ul id=running_list >
</ul>
</details>
</ul>
</details>
<h3> <img src='./imgs/code.png' title='desktop usage example' width=16px>  example :</h3>
<hr /> 

```javascript

// import library to your project
import { desktop } from "...path/desktop.js"

// make new desktop instance 
// desktop_html_element : html element for this DESKTOP
const DESKTOP = new desktop( desktop_html_element );
      
// set window html as example
DESKTOP.set.window.html( window_html_template );

// make new window 
let new_window = new desktop.new.window(...window_args);

```

|parameter|description|
| ------- | ------- |
|desktop_html_element| main element , where this desktop should be . |
