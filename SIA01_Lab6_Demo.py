# -*- coding: utf-8 -*-
"""
SIA01 - Laboratory Activity 6: FakeStore API Dashboard
Python Reference Script - Testing API Endpoints

Base URL: https://fakestoreapi.com

This script demonstrates how to interact with the FakeStoreAPI
before implementing the web dashboard.
"""

import requests
import json

BASE_URL = 'https://fakestoreapi.com'


def pretty_print(response):
    """Pretty print API responses"""
    print('Status Code:', response.status_code)
    try:
        print(json.dumps(response.json(), indent=4))
    except:
        print(response.text)


print("=" * 80)
print("FAKESTOREAPI REFERENCE TESTING")
print("=" * 80)

# ============================================================================
# PRODUCTS ENDPOINTS
# ============================================================================
print("\n" + "=" * 80)
print("1. PRODUCTS ENDPOINTS")
print("=" * 80)

print("\n--- Get all products ---")
response = requests.get(f"{BASE_URL}/products")
pretty_print(response)

print("\n--- Get single product (ID: 1) ---")
response = requests.get(f"{BASE_URL}/products/1")
pretty_print(response)

print("\n--- Get limited products (limit: 5) ---")
response = requests.get(f"{BASE_URL}/products", params={'limit': 5})
pretty_print(response)

print("\n--- Get sorted products (desc) ---")
response = requests.get(f"{BASE_URL}/products", params={'sort': 'desc'})
products_desc = response.json()
print(f"Status Code: {response.status_code}")
print(f"First product: {products_desc[0]['title']} (Price: ${products_desc[0]['price']})")
print(f"Last product: {products_desc[-1]['title']} (Price: ${products_desc[-1]['price']})")

print("\n--- Get all categories ---")
response = requests.get(f"{BASE_URL}/products/categories")
categories = response.json()
print(f"Status Code: {response.status_code}")
print(f"Available Categories: {categories}")

print("\n--- Get products by category (electronics) ---")
response = requests.get(f"{BASE_URL}/products/category/electronics")
pretty_print(response)

# ============================================================================
# ADD NEW PRODUCT
# ============================================================================
print("\n" + "=" * 80)
print("2. CREATE PRODUCT (POST)")
print("=" * 80)

new_product = {
    'title': 'Lab Product',
    'price': 99.99,
    'description': 'Created during lab activity',
    'image': 'https://i.pravatar.cc',
    'category': 'electronics'
}

print("\nRequest Body:")
print(json.dumps(new_product, indent=2))

response = requests.post(f"{BASE_URL}/products", json=new_product)
pretty_print(response)

# ============================================================================
# UPDATE PRODUCT
# ============================================================================
print("\n" + "=" * 80)
print("3. UPDATE PRODUCT (PUT)")
print("=" * 80)

updated_product = {
    'title': 'Updated Lab Product',
    'price': 120.00,
    'description': 'Updated description',
    'image': 'https://i.pravatar.cc',
    'category': 'electronics'
}

print("\nUpdating Product ID: 1")
print("Request Body:")
print(json.dumps(updated_product, indent=2))

response = requests.put(f"{BASE_URL}/products/1", json=updated_product)
pretty_print(response)

# ============================================================================
# DELETE PRODUCT
# ============================================================================
print("\n" + "=" * 80)
print("4. DELETE PRODUCT (DELETE)")
print("=" * 80)

print("\nDeleting Product ID: 1")
response = requests.delete(f"{BASE_URL}/products/1")
pretty_print(response)

# ============================================================================
# CARTS ENDPOINTS
# ============================================================================
print("\n" + "=" * 80)
print("5. CARTS ENDPOINTS")
print("=" * 80)

print("\n--- Get all carts ---")
response = requests.get(f"{BASE_URL}/carts")
all_carts = response.json()
print(f"Status Code: {response.status_code}")
print(f"Total carts: {len(all_carts)}")
print(f"First cart: {json.dumps(all_carts[0], indent=2)}")

print("\n--- Get single cart (ID: 1) ---")
response = requests.get(f"{BASE_URL}/carts/1")
pretty_print(response)

print("\n--- Get user carts (User ID: 2) ---")
response = requests.get(f"{BASE_URL}/carts/user/2")
pretty_print(response)

print("\n--- Add new cart ---")
new_cart = {
    'userId': 1,
    'date': '2026-02-24',
    'products': [
        {'productId': 1, 'quantity': 2},
        {'productId': 2, 'quantity': 1}
    ]
}
print("Request Body:")
print(json.dumps(new_cart, indent=2))
response = requests.post(f"{BASE_URL}/carts", json=new_cart)
pretty_print(response)

# ============================================================================
# USERS ENDPOINTS
# ============================================================================
print("\n" + "=" * 80)
print("6. USERS ENDPOINTS")
print("=" * 80)

print("\n--- Get all users ---")
response = requests.get(f"{BASE_URL}/users")
all_users = response.json()
print(f"Status Code: {response.status_code}")
print(f"Total users: {len(all_users)}")
print(f"First user: {json.dumps(all_users[0], indent=2)}")

print("\n--- Get single user (ID: 1) ---")
response = requests.get(f"{BASE_URL}/users/1")
pretty_print(response)

print("\n--- Add new user ---")
new_user = {
    'email': 'labuser@test.com',
    'username': 'labuser',
    'password': 'password123'
}
print("Request Body:")
print(json.dumps(new_user, indent=2))
response = requests.post(f"{BASE_URL}/users", json=new_user)
pretty_print(response)

# ============================================================================
# AUTHENTICATION
# ============================================================================
print("\n" + "=" * 80)
print("7. AUTHENTICATION")
print("=" * 80)

login_payload = {
    'username': 'mor_2314',
    'password': '83r5^_'
}

print("\n--- Login ---")
print("Request Body:")
print(json.dumps(login_payload, indent=2))
response = requests.post(f"{BASE_URL}/auth/login", json=login_payload)
pretty_print(response)

print("\n" + "=" * 80)
print("API TESTING COMPLETE")
print("=" * 80)
