// Загрузка информации о картине и обработка формы обратной связи

// Получаем ID картины из URL
const pathParts = window.location.pathname.split('/').filter(part => part);
const paintingId = pathParts[pathParts.length - 1];

async function loadPainting() {
    try {
        const response = await fetch(`/api/paintings/${paintingId}`);
        
        if (!response.ok) {
            throw new Error('Картина не найдена');
        }
        
        const painting = await response.json();
        
        const detailsContainer = document.getElementById('painting-details');
        detailsContainer.innerHTML = `
            <div class="painting-details-content">
                <div>
                    <img src="${painting.image_url}" alt="${painting.title}" class="painting-details-image"
                         onerror="this.src='https://via.placeholder.com/600x800?text=Изображение+не+найдено'">
                </div>
                <div class="painting-details-info">
                    <h1>${painting.title}</h1>
                    <h2>${painting.artist}</h2>
                    ${painting.description ? `<p>${painting.description}</p>` : ''}
                    <div class="painting-meta">
                        ${painting.year ? `<div class="meta-item"><span class="meta-label">Год:</span> ${painting.year}</div>` : ''}
                        ${painting.technique ? `<div class="meta-item"><span class="meta-label">Техника:</span> ${painting.technique}</div>` : ''}
                        ${painting.dimensions ? `<div class="meta-item"><span class="meta-label">Размеры:</span> ${painting.dimensions}</div>` : ''}
                        ${painting.price ? `<div class="meta-item"><span class="meta-label">Цена:</span> <strong>${painting.price.toLocaleString('ru-RU')} ₽</strong></div>` : ''}
                        ${painting.is_available 
                            ? '<span class="available-badge">Доступна для покупки</span>'
                            : '<span class="unavailable-badge">Не доступна</span>'
                        }
                    </div>
                </div>
            </div>
        `;
        
        // Устанавливаем ID картины в форму
        document.getElementById('painting-id').value = painting.id;
        
        // Показываем форму обратной связи
        document.getElementById('contact-form-section').style.display = 'block';
        
    } catch (error) {
        console.error('Ошибка при загрузке картины:', error);
        document.getElementById('painting-details').innerHTML = 
            '<div class="loading">Ошибка при загрузке информации о картине.</div>';
    }
}

// Обработка формы обратной связи
document.addEventListener('DOMContentLoaded', () => {
    loadPainting();
    
    const form = document.getElementById('contact-form');
    const formMessage = document.getElementById('form-message');
    
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            message: document.getElementById('message').value,
            painting_id: parseInt(document.getElementById('painting-id').value) || null
        };
        
        try {
            const response = await fetch('/api/contact', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (response.ok && data.success) {
                formMessage.className = 'form-message success';
                formMessage.textContent = data.message;
                form.reset();
            } else {
                formMessage.className = 'form-message error';
                formMessage.textContent = data.message || 'Произошла ошибка при отправке сообщения';
            }
            
        } catch (error) {
            console.error('Ошибка при отправке формы:', error);
            formMessage.className = 'form-message error';
            formMessage.textContent = 'Произошла ошибка при отправке сообщения. Пожалуйста, попробуйте еще раз.';
        }
    });
});

