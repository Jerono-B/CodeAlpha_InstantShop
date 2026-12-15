const API_URL = "http://127.0.0.1:8000/api";

// Load products from Django
async function loadProducts() {
  const productList = document.getElementById("product-list");
  const productMessage = document.getElementById("product-message");

  try {
    const response = await fetch(`${API_URL}/products/`);

    if (!response.ok) {
      throw new Error("Failed to load products");
    }

    const products = await response.json();

    productList.innerHTML = "";

    if (products.length === 0) {
      productMessage.textContent = "No products available.";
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

                            <p class="text-muted small">
                                ${product.category_name}
                            </p>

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
  } catch (error) {
    console.error("Product loading error:", error);
    productMessage.textContent = "Unable to load products. Please try again.";
  }
}

// Load categories from Django
async function loadCategories() {
  const categoryList = document.getElementById("category-list");

  try {
    const response = await fetch(`${API_URL}/categories/`);

    if (!response.ok) {
      throw new Error("Failed to load categories");
    }

    const categories = await response.json();

    categoryList.innerHTML = "";

    categories.forEach((category) => {
      categoryList.innerHTML += `
                <span class="category-badge">
                    ${category.name}
                </span>
            `;
    });
  } catch (error) {
    console.error("Category loading error:", error);
  }
}

// Run when the homepage loads
loadProducts();
loadCategories();
