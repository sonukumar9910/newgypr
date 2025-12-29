// indications varibles
var isHumber=false;
// end of variables


const humberList=()=>{
    let navbar=document.getElementsByClassName("adminnavbar")[0];
    let dataPart=document.getElementsByClassName("dataPart")[0];

    if(isHumber){
        navbar.style.display="block";
        dataPart.style.width="83%";
    }
    else{
        navbar.style.display="none";
        dataPart.style.width="100%";
    }
    isHumber=!isHumber;
    
};


var input1=document.getElementById('id_username')
var input2=document.getElementById('id_password')
if(input1!=null){
    input1.placeholder='Username'
    try{
        input2.placeholder="Password"
    }
    catch{
        
    }
}



function selected(e){
    obj=e
    localStorage.clear()
    localStorage.setItem(obj.id,true)
}

if(localStorage.key(0)){
    id=localStorage.key(0)

    document.getElementById(id).style.color="black";
    document.getElementById(id).style.backgroundColor="#E6E6FA";
}



