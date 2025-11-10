// Загрузка и отображение картин в галерее

async function loadPaintings() {
    try {
        const response = await fetch('/api/paintings?limit=100');
        const data = await response.json();
        
        const gallery = document.getElementById('gallery');
        
        if (!data.paintings || data.paintings.length === 0) {
            gallery.innerHTML = '<div class="loading">Картины не найдены</div>';
            return;
        }
        
        gallery.innerHTML = data.paintings.map(painting => `
            <a href="/painting/${painting.id}" class="painting-card">
                <img src="${painting.image_url}" alt="${painting.title}" class="painting-image" 
                     onerror="this.src='https://via.placeholder.com/300x250?text=Изображение+не+найдено'">
                <div class="painting-info">
                    <h3 class="painting-title">${painting.title}</h3>
                    <p class="painting-artist">${painting.artist}</p>
                    ${painting.year ? `<p class="painting-year">${painting.year}</p>` : ''}
                    ${painting.price ? `<p class="painting-price">${painting.price.toLocaleString('ru-RU')} ₽</p>` : ''}
                </div>
            </a>
        `).join('');
        
    } catch (error) {
        console.error('Ошибка при загрузке картин:', error);
        document.getElementById('gallery').innerHTML = 
            '<div class="loading">Ошибка при загрузке картин. Пожалуйста, обновите страницу.</div>';
    }
}

// Загружаем картины при загрузке страницы
document.addEventListener('DOMContentLoaded', loadPaintings);

