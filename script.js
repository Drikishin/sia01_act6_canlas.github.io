// FakeStore API Base URL
const BASE_URL = 'https://fakestoreapi.com';

// State
let allProducts = [];
let filteredProducts = [];

// DOM Elements
const productsGrid = document.getElementById('productsGrid');
const detailsModal = document.getElementById('detailsModal');
const closeBtn = document.querySelector('.close-btn');
const loadBtn = document.getElementById('loadBtn');
const categoryFilter = document.getElementById('categoryFilter');
const searchBox = document.getElementById('searchBox');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    setupEventListeners();
});

// Event Listeners
function setupEventListeners() {
    closeBtn.addEventListener('click', closeModal);
    loadBtn.addEventListener('click', loadProducts);
    categoryFilter.addEventListener('change', filterProducts);
    searchBox.addEventListener('input', searchProducts);
    window.addEventListener('click', (e) => {
        if (e.target === detailsModal) closeModal();
    });
}

// Fetch all products from API
async function loadProducts() {
    try {
        loadBtn.disabled = true;
        loadBtn.textContent = 'Loading...';
        
        const response = await fetch(`${BASE_URL}/products`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        allProducts = await response.json();
        filteredProducts = [...allProducts];
        
        // Populate categories dropdown
        await populateCategories();
        
        // Render table
        renderTable(filteredProducts);
        
        loadBtn.disabled = false;
        loadBtn.textContent = 'Load Products';
    } catch (error) {
        console.error('Error loading products:', error);
        showError('Failed to load products. Please try again.');
        loadBtn.disabled = false;
        loadBtn.textContent = 'Load Products';
    }
}

// Populate categories dropdown
async function populateCategories() {
    try {
        const response = await fetch(`${BASE_URL}/products/categories`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        const categories = await response.json();
        const categorySelect = document.getElementById('categoryFilter');
        
        // Clear existing options except the first one
        while (categorySelect.children.length > 1) {
            categorySelect.removeChild(categorySelect.lastChild);
        }
        
        // Add category options
        categories.forEach(category => {
            const option = document.createElement('option');
            option.value = category;
            option.textContent = category.charAt(0).toUpperCase() + category.slice(1);
            categorySelect.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Filter products by category
function filterProducts() {
    const selectedCategory = categoryFilter.value;
    
    if (selectedCategory === '') {
        filteredProducts = [...allProducts];
    } else {
        filteredProducts = allProducts.filter(product => product.category === selectedCategory);
    }
    
    // Reset search when filtering by category
    searchBox.value = '';
    renderTable(filteredProducts);
}

// Search products
function searchProducts() {
    const searchTerm = searchBox.value.toLowerCase();
    
    let productsToSearch = categoryFilter.value === '' ? allProducts : filteredProducts;
    
    filteredProducts = productsToSearch.filter(product =>
        product.title.toLowerCase().includes(searchTerm) ||
        product.description.toLowerCase().includes(searchTerm) ||
        product.category.toLowerCase().includes(searchTerm)
    );
    
    renderTable(filteredProducts);
}

// Render products grid
function renderTable(products) {
    if (products.length === 0) {
        productsGrid.innerHTML = '<div class="loading-card">No products found</div>';
        return;
    }
    
    productsGrid.innerHTML = products.map(product => `
        <div class="product-card">
            <div class="product-image-container">
                <img src="${product.image}" alt="${product.title}" onerror="this.style.display='none'">
            </div>
            <div class="product-card-body">
                <h3 class="product-card-title">${product.title}</h3>
                <span class="product-card-category">${capitalizeCategory(product.category)}</span>
                <div class="product-card-footer">
                    <span class="product-price">$${product.price.toFixed(2)}</span>
                    <span class="product-rating">
                        <span class="star">★</span>
                        ${product.rating.rate.toFixed(1)}
                    </span>
                </div>
                <button class="view-btn" onclick="showProductDetails(${product.id})">View Details</button>
            </div>
        </div>
    `).join('');
}

// Show product details in modal
function showProductDetails(productId) {
    const product = allProducts.find(p => p.id === productId);
    
    if (!product) return;
    
    // Populate modal with product data
    document.getElementById('modalImage').src = product.image;
    document.getElementById('modalImage').alt = product.title;
    document.getElementById('modalTitle').textContent = product.title;
    document.getElementById('modalCategory').textContent = capitalizeCategory(product.category);
    document.getElementById('modalPrice').textContent = `$${product.price.toFixed(2)}`;
    document.getElementById('modalRating').textContent = product.rating.rate.toFixed(1);
    document.getElementById('modalCount').textContent = `(${product.rating.count} reviews)`;
    document.getElementById('modalDescription').textContent = product.description;
    
    // Show modal
    detailsModal.classList.add('active');
    document.body.style.overflow = 'hidden';
}

// Close modal
function closeModal() {
    detailsModal.classList.remove('active');
    document.body.style.overflow = 'auto';
}

// Utility function to capitalize category
function capitalizeCategory(category) {
    return category
        .split(' ')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}

// Show error message
function showError(message) {
    productsGrid.innerHTML = `<div class="loading-card" style="color: red;">${message}</div>`;
}
