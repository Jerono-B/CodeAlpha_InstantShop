const API_URL = "http://127.0.0.1:8000/api";

let allProducts = [];

async function loadProducts() {
  const productList = document.getElementById("product-list");
  const productMessage = document.getElementById("product-message");

  try {
    const response = await fetch(`${API_URL}/products/`);

    if (!response.ok) {
      throw new Error("Failed to load products");
    }

    allProducts = await response.json();

    displayProducts(allProducts);
  } catch (error) {
    console.error("Product loading error:", error);
    productMessage.textContent = "Unable to load products. Please try again.";
  }
}

function displayProducts(products) {
  const productList = document.getElementById("product-list");
  const productMessage = document.getElementById("product-message");

  productList.innerHTML = "";

  if (products.length === 0) {
    productMessage.textContent = "No products found.";
    return;
  }

  productMessage.textContent = "";

  products.forEach((product) => {
    const imageUrl = product.image
      ? `http://127.0.0.1:8000${product.image}`
      : "";

    productList.innerHTML += `
            <div class="col-md-4 col-lg-3">
                <div class="card product-card h-100">
                    ${
                      imageUrl
                        ? `<img src="${imageUrl}" class="card-img-top product-image" alt="${product.name}">`
                        : `<div class="product-image d-flex align-items-center justify-content-center bg-light">No image</div>`
                    }

                    <div class="card-body">
                        <h5 class="card-title">${product.name}</h5>
                        <p class="text-muted small">${product.category_name}</p>

                        <p class="price">
                            KSh ${Number(product.price).toLocaleString("en-KE")}
                        </p>

                        <a href="product-detail.html?id=${product.id}"
                           class="btn btn-shop w-100">
                            View Product
                        </a>
                    </div>
                </div>
            </div>
        `;
  });
}

async function loadCategories() {
  const categoryFilter = document.getElementById("category-filter");

  try {
    const response = await fetch(`${API_URL}/categories/`);

    if (!response.ok) {
      throw new Error("Failed to load categories");
    }

    const categories = await response.json();

    categories.forEach((category) => {
      categoryFilter.innerHTML += `
                <option value="${category.id}">
                    ${category.name}
                </option>
            `;
    });

    // Check whether the URL contains a category ID.
    const params = new URLSearchParams(window.location.search);
    const selectedCategory = params.get("category");

    if (selectedCategory) {
      categoryFilter.value = selectedCategory;
    }

    filterProducts();
  } catch (error) {
    console.error("Category loading error:", error);
  }
}

function filterProducts() {
  const searchInput = document
    .getElementById("search-input")
    .value.toLowerCase();
  const selectedCategory = document.getElementById("category-filter").value;

  const filteredProducts = allProducts.filter((product) => {
    const matchesSearch = product.name.toLowerCase().includes(searchInput);

    const matchesCategory =
      selectedCategory === "" ||
      product.category.toString() === selectedCategory;

    return matchesSearch && matchesCategory;
  });

  displayProducts(filteredProducts);
}

// Listen for search and category changes.
document
  .getElementById("search-input")
  .addEventListener("input", filterProducts);
document
  .getElementById("category-filter")
  .addEventListener("change", filterProducts);

// Load data when the page opens.
loadProducts();
loadCategories();
