// Toggle Sidebar on Mobile
const menuToggle = document.getElementById('menu-toggle');
const sidebar = document.getElementById('sidebar');

function checkResponsive() {
    if (window.innerWidth <= 768) {
        menuToggle.style.display = 'block';
    } else {
        menuToggle.style.display = 'none';
        sidebar.classList.remove('active');
    }
}

window.addEventListener('resize', checkResponsive);
checkResponsive(); // Init

menuToggle.addEventListener('click', () => {
    sidebar.classList.toggle('active');
});

// Toast Notification Logic
function showToast(message) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.classList.add('show');
    
    // Ocultar después de 3 segundos
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Interacción básica en la barra de búsqueda
const searchInput = document.querySelector('.search-input');
if(searchInput) {
    searchInput.addEventListener('input', function(e) {
        const textBusqueda = e.target.value.toLowerCase();
        // Busca todas las filas de las tablas en la página (omitiendo el thead)
        const filasTabla = document.querySelectorAll('.custom-table tbody tr');
        
        filasTabla.forEach(fila => {
            // Obtiene todo el texto de la fila
            const textoFila = fila.textContent.toLowerCase();
            // Si el texto de la fila incluye lo que escribimos, se muestra, si no, se oculta
            if(textoFila.includes(textBusqueda)) {
                fila.style.display = '';
            } else {
                fila.style.display = 'none';
            }
        });
    });
}
/* =========================
   LÓGICA GESTIÓN DE USUARIOS
   ========================= */
document.addEventListener('DOMContentLoaded', function() {
    // Verificar si existen las pestañas en esta página antes de ejecutar
    const tabs = document.querySelectorAll('.tab-btn');
    const cards = document.querySelectorAll('.user-card-item');

    if (tabs.length > 0 && cards.length > 0) {
        tabs.forEach(tab => {
            tab.addEventListener('click', () => {
                // Remover clase activa de todos
                tabs.forEach(t => t.classList.remove('active'));
                // Agregar activa al clickeado
                tab.classList.add('active');

                const filter = tab.getAttribute('data-filter');

                cards.forEach(card => {
                    if (filter === 'all' || card.getAttribute('data-role') === filter) {
                        card.style.display = 'flex';
                    } else {
                        card.style.display = 'none';
                    }
                });
            });
        });
    }
});

/* =========================
   LÓGICA MONITOREO IOT (Leaflet)
   ========================= */

// Función para inicializar el mapa (se ejecuta solo si estamos en la página iot)
function initIoTMap() {
    // Verificar si existe el div del mapa
    const mapContainer = document.getElementById('map');
    if (!mapContainer) return;

    // Coordenadas iniciales (Centro genérico, ej. Ciudad de México)
    const map = L.map('map').setView([19.4326, -99.1332], 13);

    // Capa del mapa (OpenStreetMap - Gratis)
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    // Datos simulados de pacientes
    const patients = [
        { name: "Robert Miller", lat: 19.435, lng: -99.135, status: "critical", img: "https://picsum.photos/seed/robert/50/50" },
        { name: "Margaret T.", lat: 19.430, lng: -99.130, status: "safe", img: "https://picsum.photos/seed/margaret/50/50" },
        { name: "Evelyn R.", lat: 19.438, lng: -99.128, status: "critical", img: "https://picsum.photos/seed/evelyn/50/50" },
        { name: "Arthur T.", lat: 19.425, lng: -99.140, status: "warning", img: "https://picsum.photos/seed/arthurp/50/50" }
    ];

    // Iconos personalizados (CSS puro para evitar imágenes rotas)
    function createCustomIcon(color) {
        return L.divIcon({
            className: 'custom-div-icon',
            html: `<div style="background-color: ${color}; width: 16px; height: 16px; border-radius: 50%; border: 3px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.3);"></div>`,
            iconSize: [20, 20],
            iconAnchor: [10, 10]
        });
    }

    // Agregar marcadores
    patients.forEach(p => {
        let color = '#10B981'; // Verde (Safe)
        if (p.status === 'critical') color = '#EF4444'; // Rojo
        if (p.status === 'warning') color = '#F59E0B'; // Naranja

        const marker = L.marker([p.lat, p.lng], { icon: createCustomIcon(color) }).addTo(map);

        // Contenido del popup
        const popupContent = `
            <div class="popup-patient">
                <img src="${p.img}" alt="Pac">
                <h4>${p.name}</h4>
                <p>Estado: ${p.status.toUpperCase()}</p>
                <button class="popup-btn" onclick="showToast('Ver detalles de ${p.name}')">Ver Paciente</button>
            </div>
        `;
        marker.bindPopup(popupContent);
    });
}

// Ejecutar al cargar
document.addEventListener('DOMContentLoaded', () => {
    initIoTMap();
});

// Función para simular alerta flotante
function simulateAlert() {
    const alertBox = document.getElementById('floatingAlert');
    if(alertBox) {
        alertBox.classList.remove('hidden');
        showToast('¡Nueva Alerta de Zona detectada!');
    }
}

function hideFloatingAlert() {
    const alertBox = document.getElementById('floatingAlert');
    if(alertBox) {
        alertBox.classList.add('hidden');
    }
}

function resetMap() {
    showToast('Recargando datos del mapa...');
    // Aquí iría la lógica para refrescar los marcadores
    initIoTMap(); 
}

/* =========================
   LÓGICA REPORTES CLÍNICOS 
   ========================= */
function generateReport(event) {
    if(event) event.preventDefault(); // Evita que el formulario recargue la página

    const startDate = document.getElementById('startDate').value;
    const endDate = document.getElementById('endDate').value;
    const type = document.getElementById('scaleType').value;

    if (!startDate || !endDate) {
        alert("Por favor selecciona ambas fechas.");
        return;
    }
    if (new Date(startDate) > new Date(endDate)) {
        alert("La fecha de inicio no puede ser posterior a la fecha fin.");
        return;
    }

    const btn = document.querySelector('#reportForm button[type="submit"]');
    const originalText = btn.innerHTML;
    
    btn.disabled = true;
    btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Procesando en Servidor...';

    // EJEMPLO DE PETICIÓN AJAX (Fetch API)
    // Aquí mandamos los datos a Flask sin recargar la página
    fetch('/admin/api/generar_reporte', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            fecha_inicio: startDate,
            fecha_fin: endDate,
            tipo: type
        })
    })
    .then(response => {
        if(!response.ok) throw new Error("Error en el servidor");
        return response.json(); 
    })
    .then(data => {
        // Aquí Flask nos devolvería los datos y actualizamos la vista
        showToast(`¡Reporte generado! Se encontraron ${data.total_registros || 0} registros.`);
        
        // Aquí podrías inyectar los datos en una tabla usando document.createElement()
    })
    .catch(error => {
        console.error('Error:', error);
        showToast("Hubo un problema al generar el reporte.");
    })
    .finally(() => {
        btn.disabled = false;
        btn.innerHTML = originalText;
    });
}

/* =========================
   LÓGICA LOG DE AUDITORÍA
   ========================= */
function filterAuditLogs(event) {
    if(event) event.preventDefault();

    const btn = document.querySelector('#auditForm button[type="submit"]');
    const originalText = btn.innerHTML;
    const moduleFilter = document.getElementById('moduleSelect').value; // Asumiendo que tienes un select con este ID
    
    btn.disabled = true;
    btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Filtrando...';

    setTimeout(() => {
        btn.disabled = false;
        btn.innerHTML = originalText;
        
        // Lógica de filtrado visual en la tabla
        const rows = document.querySelectorAll('.audit-table tbody tr');
        let count = 0;
        rows.forEach(row => {
            // Suponiendo que el módulo está en la segunda columna (index 1)
            const rowModule = row.cells[1] ? row.cells[1].textContent.trim().toLowerCase() : '';
            if(moduleFilter === 'todos' || rowModule === moduleFilter.toLowerCase() || !moduleFilter) {
                row.style.display = '';
                count++;
            } else {
                row.style.display = 'none';
            }
        });

        showToast(`Se encontraron ${count} registros.`);
    }, 800);
}