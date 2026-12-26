const cart = document.getElementById('cart-button');
const buy = document.getElementById('buy-button');

function add_cart(){
    cart.innerHTML = "Added";
    cart.style.backgroundColor = "#011627" ;
    cart.style.color = "#fdfffc";
    cart.classList.remove("fa-cart-shopping");
    cart.classList.add("fa-circle-check");
}

buy.addEventListener('click',()=>{
    const url = buy.dataset.url;
    window.location.href = url;
})

cart.addEventListener('click',()=>{
    const url = cart.dataset.url;
    window.location.href = url;
})