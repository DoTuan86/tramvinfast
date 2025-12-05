// Cấu hình URL API (Localhost Django)
const API_URL = 'http://127.0.0.1:8000/api/stations/';

// Biến lưu trữ bản đồ
let map;

// Hàm khởi tạo bản đồ
function initMap() {
    // 1. Khởi tạo map và đặt view mặc định (Hà Nội)
    // Cú pháp: L.map('id-cua-div').setView([lat, lng], zoomLevel)
    map = L.map('map').setView([21.0285, 105.8542], 13);

    // 2. Thêm lớp nền (Tile Layer) từ OpenStreetMap
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);

    // 3. Gọi hàm tải dữ liệu
    loadStations();
}

// Hàm tải dữ liệu từ API Django (Giống hệt trước đây)
async function loadStations() {
    try {
        const response = await fetch(API_URL);
        if (!response.ok) {
            throw new Error(`Lỗi HTTP: ${response.status}`);
        }
        const stations = await response.json();
        
        // Lặp qua danh sách và vẽ marker
        stations.forEach(station => {
            addMarker(station);
        });

    } catch (error) {
        console.error('Không thể tải dữ liệu trạm sạc:', error);
        alert('Không kết nối được với Server Django!');
    }
}

// Hàm thêm Marker (Dùng cú pháp Leaflet)
function addMarker(station) {
    // Leaflet dùng mảng [lat, lng] thay vì object {lat, lng}
    const lat = parseFloat(station.lat);
    const lng = parseFloat(station.lng);

    // 1. Tạo Marker
    const marker = L.marker([lat, lng]).addTo(map);

    // 2. Tạo nội dung Popup
    const popupContent = `
        <div style="min-width: 200px">
            <h3 style="margin-top: 0; color: #0078A8;">${station.name}</h3>
            <p><b>📍 Địa chỉ:</b> ${station.address}</p>
            <p><b>⚡ Trạng thái:</b> <span style="color: ${getStatusColor(station.status)}"><b>${station.status}</b></span></p>
            <p><b>🔌 Cổng sạc:</b> ${station.ports}</p>
        </div>
    `;

    // 3. Gắn Popup vào Marker (Click sẽ hiện)
    marker.bindPopup(popupContent);
}

// Hàm phụ trợ để lấy màu chữ dựa trên trạng thái
function getStatusColor(status) {
    if (status === 'Available') return 'green';
    if (status === 'In Use') return 'orange';
    return 'red'; // Offline
}

// Chạy hàm khởi tạo ngay khi script được tải
initMap();