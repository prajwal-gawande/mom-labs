// ===================================
// MomLabs - Frontend JavaScript
// ===================================

// Confirm JS loaded
document.addEventListener("DOMContentLoaded", function () {
  console.log("MomLabs JS loaded successfully");
});

// -----------------------------------
// Scroll to Packages Section
// -----------------------------------
function scrollToPackages() {
  const section = document.getElementById("packages");
  if (section) {
    section.scrollIntoView({ behavior: "smooth" });
  }
}

// -----------------------------------
// Upload Prescription (Placeholder)
// -----------------------------------
function uploadPrescription() {
  alert("Prescription upload feature will be available soon.");
}

// -----------------------------------
// Add to Cart feedback (UI only)
// -----------------------------------
function addedToCart() {
  alert("Package added to cart successfully!");
}

// -----------------------------------
// Profile Form Validation
// -----------------------------------
function validateProfile() {
  const name = document.getElementById("name").value.trim();
  const age = document.getElementById("age").value.trim();
  const email = document.getElementById("email").value.trim();

  if (name === "" || age === "") {
    alert("Please fill all required fields.");
    return false;
  }

  if (email !== "" && !email.includes("@")) {
    alert("Please enter a valid email address.");
    return false;
  }

  return true;
}

// -----------------------------------
// Future Ready - AJAX Example
// -----------------------------------
function addToCartAjax(packageId) {
  fetch(`/add-to-cart/${packageId}`)
    .then(response => {
      if (response.ok) {
        alert("Added to cart!");
      } else {
        alert("Please login first");
      }
    });
}
