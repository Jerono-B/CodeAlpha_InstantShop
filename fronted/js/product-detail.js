const API_URL = "http://127.0.0.1:8000/api";

// Get the product ID from the page URL.
const params = new URLSearchParams(window.location.search);
const productId = params.get("id");

async function loadProductDetails() {
  const productDetails = document.getElementById("product-details");
  const productMessage = document.getElementById("product-message");

  if (!productId) {
    productMessage.textContent = "No product was selected.";
    return;
  }

  try {
    const response = await fetch(`${API_URL}/products/${productId}/`);

    if (!response.ok) {
      throw new Error("Product not found");
    }

    const product = await response.json();

    const imageUrl = product.image
      ? `http://127.0.0.1:8000${product.image}`
      : "";

    productDetails.innerHTML = `
            <div class="row g-5 align-items-center">

                <div class="col-md-6">
                    ${
                      imageUrl
                        ? `<img src="${imageUrl}" 
                                class="img-fluid rounded product-image" 
                                alt="${product.name}">`
                        : `<div class="bg-light p-5 text-center">No image available</div>`
                    }
                </div>

                <div class="col-md-6">
                    <p class="text-muted">${product.category_name}</p>

                    <h2>${product.name}</h2>

                    <h4 class="price my-3">
                        KSh ${Number(product.price).toLocaleString("en-KE")}
                    </h4>

                    <p>${product.description}</p>

                    <p>
                        <strong>Available stock:</strong> ${product.stock}
                    </p>

                    <button class="btn btn-shop w-100" 
                        id="add-to-cart-btn"
                        ${product.stock === 0 ? "disabled" : ""}>
                        ${product.stock === 0 ? "Out of Stock" : "Add to Cart"}
                    </button>
                </div>

            </div>
        `;
  } catch (error) {
    console.error("Product details error:", error);
    productMessage.textContent = "Unable to load this product.";
  }
}

loadProductDetails();
