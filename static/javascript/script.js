const check = document.getElementById("checkbox");
const sidebar = document.getElementById("sidebar");
const cart = document.getElementById("cart");

check.addEventListener('change',()=>{
    if(check.checked){
        sidebar.classList.remove('inactive');
    }
    else{
        sidebar.classList.add('inactive')
    }
})

cart.addEventListener("click",()=>{
    const url = cart.dataset.url;
    window.location.href = url;
})