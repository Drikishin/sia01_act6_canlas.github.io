# Bogus Retailer - FakeStore API Dashboard

A professional product dashboard that consumes the FakeStoreAPI and displays products in an interactive table with detailed popup views.

## Features

✅ **Products Table** - Display all products from FakeStoreAPI in a clean table format
✅ **Product Details Modal** - Click any product to see full details including image, description, category, price, and ratings
✅ **Category Filter** - Filter products by category (electronics, jewelery, men's clothing, women's clothing)
✅ **Search Functionality** - Search products by title, description, or category
✅ **Responsive Design** - Works on desktop, tablet, and mobile devices
✅ **Professional Branding** - Custom store logo and branded dashboard with gradient styling

## Project Files

- **index.html** - Main HTML structure with table and modal popup
- **styles.css** - Professional CSS styling with animations and responsive design
- **script.js** - JavaScript that fetches API data and handles interactions
- **SIA01_Lab6_Demo.py** - Python reference script for understanding API endpoints

## How to Use

### Local Testing

1. Open `index.html` in your web browser
2. Click "Load Products" to fetch data from FakeStoreAPI
3. Browse products in the table
4. Click the "View" button to see product details in a popup
5. Use the category filter or search box to find specific products

### Live Deployment on GitHub Pages

1. Create a new GitHub repository named `bogusretailer`
2. Push these files to the repository:
   ```
   - index.html
   - styles.css
   - script.js
   ```
3. Go to repository Settings → Pages
4. Under "Source", select "Deploy from a branch"
5. Select `main` branch and `/ (root)` folder
6. Your dashboard will be available at: `https://andrikbrenthcanlas.github.io/bogusretailer/`

## API Endpoints Used

The dashboard uses the following FakeStoreAPI endpoints:

- `GET /products` - Fetch all products
- `GET /products/categories` - Fetch available categories

## Technical Details

### Technologies
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients, animations, and flexbox
- **JavaScript ES6** - Fetch API for REST calls, DOM manipulation
- **FakeStoreAPI** - Public API for product data

### Key JavaScript Functions

- `loadProducts()` - Fetches all products and categories from API
- `renderTable(products)` - Renders product data in HTML table
- `showProductDetails(productId)` - Opens modal with product details
- `filterProducts()` - Filters by selected category
- `searchProducts()` - Searches products by keyword
- `capitalizeCategory()` - Utility to format category names

### Responsive Breakpoints
- Desktop: Full layout
- Tablet (≤768px): Stacked controls, adjusted spacing
- Mobile (≤480px): Compact fonts, full-width buttons, reduced padding

## API Response Structure

Each product object includes:
```json
{
  "id": 1,
  "title": "Product Name",
  "price": 109.95,
  "description": "Product description...",
  "category": "electronics",
  "image": "https://...",
  "rating": {
    "rate": 3.9,
    "count": 120
  }
}
```

## Styling Features

- **Color Scheme**: Red (#FF6B6B) and Purple (#667eea, #764ba2) gradient
- **Hover Effects**: Table rows highlight, buttons scale on hover
- **Animations**: Floating logo, smooth modal transitions
- **Accessibility**: Proper contrast ratios, semantic HTML, focus states

## Browser Compatibility

- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- IE11: ❌ Not supported (uses ES6 features)

## Notes

- Products are fetched from a public, free API (no authentication required)
- Changes made through POST/PUT/DELETE operations are simulated (API resets daily)
- No backend database - all data comes from FakeStoreAPI
- CORS is enabled on FakeStoreAPI, so fetch calls work directly from the browser

## Lab Activity Completion

This dashboard fulfills all lab requirements:

✅ Consumes FakeStoreAPI using JavaScript fetch()
✅ Dynamically generates HTML table from API data
✅ Implements click events to show product details
✅ Displays detailed data in a modal popup
✅ Applies professional CSS styling for clarity and usability
✅ Can be deployed to GitHub Pages for public access

---

**Created**: February 2026
**Status**: Ready for deployment
