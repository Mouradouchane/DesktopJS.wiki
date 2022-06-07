<h1> <img src=./imgs/object.png title=object width=28px>  desktop.get : </h1>
<h3> <img src=./imgs/info.png title=info width=16px>  about :</h3>
<p> get object provide a lot of functions that allow you to get properties from desktop object </p><h3> <img src=./imgs/list.png title=list of objects functions ... width=16px>  table of content :</h3>
<details id=desktop_deatils open >
<summary id=desktop_summary >
<img src=./imgs/class.png width='18px' title=class >
<a target='_blank' href=./desktop > desktop </a>
</summary><ul id=desktop_list >
<details id=set_deatils close >
<summary id=set_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.set > set </a>
</summary><ul id=set_list >
<details id=window_deatils close >
<summary id=window_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href= > window </a>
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
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.get > get </a>
</summary><ul id=get_list >
<details id=window_deatils close >
<summary id=window_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href= > window </a>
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
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.new > new </a>
</summary><ul id=new_list >
<li id=window_list >
<img src=./imgs/function.png width='18px' title=function >
<a target='_blank' href= > window </a>
</li></ul>
</details>
<details id=delete_deatils close >
<summary id=delete_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.delete > delete </a>
</summary><ul id=delete_list >
</ul>
</details>
<details id=env_deatils close >
<summary id=env_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.env > env </a>
</summary><ul id=env_list >
</ul>
</details>
<details id=running_deatils close >
<summary id=running_summary >
<img src=./imgs/object.png width='18px' title=object >
<a target='_blank' href=./desktop.running > running </a>
</summary><ul id=running_list >
</ul>
</details>
</ul>
</details>

* <img src=./imgs/function.png title=function width=16px>html

* <img src=./imgs/function.png title=function width=16px>css
<h3> <img src=./imgs/code.png title=example of code width=16px>  example :</h3>

```javascript
// make new desktop object
const DESKTOP = new desktop();

// set window html template to DESKTOP
DESKTOP.set.window.html( win_html );

// using "get object" for getting window html 
console.log( DESKTOP.get.window.html() );
```