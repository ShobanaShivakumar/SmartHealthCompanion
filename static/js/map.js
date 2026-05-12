// map.js - Emergency Map Functions
let map;
let markers = [];

function initMap() {
    // Default to Chennai coordinates
    const defaultLocation = { lat: 13.0827, lng: 80.2707 };
    
    map = new google.maps.Map(document.getElementById('map'), {
        center: defaultLocation,
        zoom: 12,
        styles: [
            { elementType: "geometry", stylers: [{ color: "#242f3e" }] },
            { elementType: "labels.text.stroke", stylers: [{ color: "#242f3e" }] },
            { elementType: "labels.text.fill", stylers: [{ color: "#746855" }] }
        ]
    });

    // Add sample hospitals
    const hospitals = [
        { name: "Apollo Hospital", lat: 13.0674, lng: 80.2376, phone: "04428296494" },
        { name: "Fortis Malar Hospital", lat: 13.0067, lng: 80.2573, phone: "04442892222" },
        { name: "MIOT International", lat: 13.0359, lng: 80.2031, phone: "04442002288" },
        { name: "Global Hospitals", lat: 13.0125, lng: 80.2069, phone: "04439898989" }
    ];

    hospitals.forEach(hospital => {
        const marker = new google.maps.Marker({
            position: { lat: hospital.lat, lng: hospital.lng },
            map: map,
            title: hospital.name,
            icon: {
                url: "http://maps.google.com/mapfiles/ms/icons/red-dot.png"
            }
        });

        const infoWindow = new google.maps.InfoWindow({
            content: `
                <div style="color: black; padding: 10px;">
                    <h3>🏥 ${hospital.name}</h3>
                    <p>Emergency: ${hospital.phone}</p>
                    <button onclick="callHospital('${hospital.phone}')" 
                            style="background: #ff4444; color: white; border: none; padding: 5px 10px; border-radius: 5px; cursor: pointer;">
                        🚑 Call Now
                    </button>
                </div>
            `
        });

        marker.addListener('click', () => {
            infoWindow.open(map, marker);
        });

        markers.push(marker);
    });
}

function callHospital(phone) {
    if (confirm(`Call ${phone}?`)) {
        window.open(`tel:${phone}`);
    }
}

function findNearbyHospitals() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition((position) => {
            const userLocation = {
                lat: position.coords.latitude,
                lng: position.coords.longitude
            };
            
            map.setCenter(userLocation);
            
            // Add user location marker
            new google.maps.Marker({
                position: userLocation,
                map: map,
                title: "Your Location",
                icon: {
                    url: "http://maps.google.com/mapfiles/ms/icons/blue-dot.png"
                }
            });
            
            alert("Found your location! Showing nearby hospitals.");
        });
    } else {
        alert("Geolocation is not supported by this browser.");
    }
}

function callAmbulance() {
    if (confirm("Call Emergency Ambulance (108)?")) {
        window.open('tel:108');
    }
}