// API endpoint
const API_URL = 'http://localhost:8000';

// Fungsi untuk melakukan pencarian
async function performSearch() {
    const query = document.getElementById('searchInput').value.trim();
    const resultsContainer = document.getElementById('results');

    if (!query) {
        resultsContainer.innerHTML = '<p>Silakan masukkan kata kunci pencarian</p>';
        return;
    }

    // Tampilkan loading
    resultsContainer.innerHTML = '<p>Mencari...</p>';

    try {
        const response = await fetch(`${API_URL}/search`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            },
            body: JSON.stringify({
                query: query,
                top_k: 5
            })
        });

        if (!response.ok) {
            throw new Error('Gagal melakukan pencarian');
        }

        const data = await response.json();
        displayResults(data.results);
    } catch (error) {
        console.error('Error:', error);
        resultsContainer.innerHTML = '<p>Terjadi kesalahan saat melakukan pencarian. Silakan coba lagi.</p>';
    }
}

// Fungsi untuk menampilkan hasil pencarian
function displayResults(results) {
    const resultsContainer = document.getElementById('results');

    if (!results || results.length === 0) {
        resultsContainer.innerHTML = '<p>Tidak ada hasil yang ditemukan.</p>';
        return;
    }

    let html = '<div class="results-list">';
    results.forEach(result => {
        html += `
            <div class="result-item">
                <h2>${result.title || 'Judul tidak tersedia'}</h2>
                <p>${result.content || 'Deskripsi tidak tersedia'}</p>
            </div>
        `;
    });
    html += '</div>';

    resultsContainer.innerHTML = html;
}

// Event listeners
document.addEventListener('DOMContentLoaded', () => {
    const searchButton = document.getElementById('searchButton');
    const searchInput = document.getElementById('searchInput');

    if (searchButton) {
        searchButton.addEventListener('click', performSearch);
    }

    if (searchInput) {
        searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
    }

    // Set focus ke input search saat halaman dimuat
    if (searchInput) {
        searchInput.focus();
    }
});