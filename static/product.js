const cart = document.getElementById('cart-button');

function add_cart(){
    cart.innerHTML = "Added";
    cart.style.backgroundColor = "#011627" ;
    cart.style.color = "#fdfffc";
    cart.classList.remove("fa-cart-shopping");
    cart.classList.add("fa-circle-check");
}
