const hamBurgurBtn = document.querySelector('#menu-toggle');
const dropdownBox = document.querySelector("#dropdown");
const searchToggle = document.querySelector('.search-toggle');
const searchField = document.querySelector('.search-box');
const logo = document.querySelector('.nav-left');

hamBurgurBtn.addEventListener('click', () => {
    hamBurgurBtn.style.borderRadius = hamBurgurBtn.style.borderRadius === '50%' ? '8px' : '50%';
    dropdownBox.style.display = dropdownBox.style.display === 'flex' ? 'none' : 'flex';
})

document.addEventListener('click', (e) => {
    
    if (e.target != hamBurgurBtn && e.target != dropdownBox) {
        dropdownBox.style.display = 'none';
        hamBurgurBtn.style.borderRadius = '8px';
    }

    if (searchToggle?.classList.contains('hide') && !searchToggle.contains(e.target) && !searchField.contains(e.target)) {

        searchField?.classList.remove('show');
        searchToggle?.classList.remove('hide');
        logo?.classList.remove('hide');
    }
})

searchToggle?.addEventListener('click', (e) => {

    const searchOn = searchToggle.classList.contains('hide');
    if (!searchOn) {
        searchField?.classList.add('show');
        searchToggle?.classList.add('hide');
        logo?.classList.add('hide');
    }
})