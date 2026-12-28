//Tema dark
const buttonTheme = document.querySelector("#button-theme")
const body = document.querySelector("body")

const savedTheme = localStorage.getItem("theme")
if(savedTheme === "dark"){
    body.classList.add("dark-mode")
    buttonTheme.textContent = "☀️"
}

buttonTheme.addEventListener("click", () => {

    body.classList.toggle("dark-mode")

    const isDarkMode = body.classList.contains("dark-mode")
    buttonTheme.textContent = isDarkMode ? "☀️" : "🌙"

    localStorage.setItem("theme", isDarkMode ? "dark" : "light")
})

//Barra de pesquisa funcional
const searchInput = document.querySelector("#search-input")
const moviesLinks = document.querySelectorAll(".movie-card-link")

searchInput?.addEventListener("input", () => {
    const searchTerm = searchInput.value.toLowerCase()

    moviesLinks.forEach(link => {
        const movieTitle = link.querySelector("h3").textContent.toLowerCase()

        if(movieTitle.includes(searchTerm)){
            link.style.display = "block"
        }
        else{
            link.style.display = "none"
        }
    })
})