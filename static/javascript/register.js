var password = document.getElementById("password")
var eye = document.querySelector("#eye")
var eye_button = document.querySelector("#eye-button")

function show_hide_password(){
    if (eye.className === 'hidden'){
        password.type = 'text'
        eye_button.classList.remove("fa-eye")
        eye_button.classList.add("fa-eye-slash")
        eye.classList.remove('hidden')
        // eye.classList.add('show')
    }
    else{
        password.type = 'password'
        eye_button.classList.remove("fa-eye-slash")
        eye_button.classList.add("fa-eye")
        eye.classList.add('hidden')
    }
}