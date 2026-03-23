document.addEventListener('DOMContentLoaded', () => {
    // ---- AUTHENTICATION MODAL LOGIC ----
    const loginModal = document.getElementById('loginModal');
    const loginBtn = document.getElementById('loginBtn');
    let closeBtns = document.getElementsByClassName('close-btn');
    const userInfoText = document.getElementById('userInfoText');

    const loginFormContainer = document.getElementById('loginForm');
    const signupFormContainer = document.getElementById('signupForm');
    const switchToSignup = document.getElementById('switchToSignup');
    const switchToLogin = document.getElementById('switchToLogin');

    const actualLoginForm = document.getElementById('actualLoginForm');
    const actualSignupForm = document.getElementById('actualSignupForm');

    if (loginBtn) {
        loginBtn.addEventListener('click', () => {
            loginModal.style.display = 'flex';
            loginFormContainer.classList.remove('hidden');
            signupFormContainer.classList.add('hidden');
        });
    }

    for (let btn of closeBtns) {
        btn.addEventListener('click', () => { loginModal.style.display = 'none'; });
    }

    window.addEventListener('click', (e) => {
        if (e.target == loginModal) loginModal.style.display = 'none';
    });

    if (switchToSignup) {
        switchToSignup.addEventListener('click', () => {
            loginFormContainer.classList.add('hidden');
            signupFormContainer.classList.remove('hidden');
        });
    }

    if (switchToLogin) {
        switchToLogin.addEventListener('click', () => {
            signupFormContainer.classList.add('hidden');
            loginFormContainer.classList.remove('hidden');
        });
    }

    if (actualSignupForm) {
        actualSignupForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const name = document.getElementById('signupName').value;
            const identifier = document.getElementById('signupIdentifier').value;
            const password = document.getElementById('signupPassword').value;

            try {
                const response = await fetch('http://localhost:8081/api/signup', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ name, identifier, password })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    alert("Account created successfully! Logging you in.");
                    performLogin(name);
                } else {
                    alert(data.error || "An error occurred.");
                }
            } catch (error) {
                console.error("Signup error:", error);
                alert("Could not connect to the server.");
            }
        });
    }

    if (actualLoginForm) {
        actualLoginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const identifier = document.getElementById('loginIdentifier').value;
            const password = document.getElementById('loginPassword').value;

            try {
                const response = await fetch('http://localhost:8081/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ identifier, password })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    alert("Login successful!");
                    performLogin(data.name);
                } else {
                    alert(data.error || "Invalid username or password.");
                }
            } catch (error) {
                console.error("Login error:", error);
                alert("Could not connect to the server.");
            }
        });
    }

    function performLogin(userName) {
        loginModal.style.display = 'none';
        if (userInfoText) userInfoText.textContent = "Hi, " + userName.split(' ')[0];
        if (actualLoginForm) actualLoginForm.reset();
        if (actualSignupForm) actualSignupForm.reset();
        localStorage.setItem('meerayCurrentUser', userName);
    }

    const currentUser = localStorage.getItem('meerayCurrentUser');
    if (currentUser && userInfoText) {
        userInfoText.textContent = "Hi, " + currentUser.split(' ')[0];
    }

    // ---- CART LOGIC ----
    const cartSidebar = document.getElementById('cartSidebar');
    const cartOverlay = document.getElementById('cartOverlay');
    const cartBtn = document.getElementById('cartBtn');
    const closeCartBtn = document.getElementById('closeCartBtn');
    const cartItemsContainer = document.getElementById('cartItemsContainer');
    const cartCount = document.getElementById('cartCount');
    const cartTotalPrice = document.getElementById('cartTotalPrice');
    const checkoutBtn = document.getElementById('checkoutBtn');

    let cart = JSON.parse(localStorage.getItem('meerayCart')) || [];

    function updateCartUI() {
        if (!cartItemsContainer) return;
        cartItemsContainer.innerHTML = '';
        let total = 0;
        let count = 0;

        cart.forEach((item, index) => {
            total += parseInt(item.price);
            count += 1;

            const itemHTML = `
                <div class="cart-item">
                    <img src="${item.image}" alt="${item.name}">
                    <div class="cart-item-details">
                        <div class="cart-item-title">${item.name}</div>
                        <div class="cart-item-size">Size: ${item.size}</div>
                        <div class="cart-item-price">Rs. ${parseFloat(item.price).toLocaleString('en-IN')}</div>
                        <button class="cart-item-remove" data-index="${index}">Remove</button>
                    </div>
                </div>
            `;
            cartItemsContainer.insertAdjacentHTML('beforeend', itemHTML);
        });

        if (cartCount) cartCount.textContent = count;
        if (cartTotalPrice) cartTotalPrice.textContent = 'Rs. ' + total.toLocaleString('en-IN');

        localStorage.setItem('meerayCart', JSON.stringify(cart));

        // attach remove listeners
        document.querySelectorAll('.cart-item-remove').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const idx = e.target.getAttribute('data-index');
                cart.splice(idx, 1);
                updateCartUI();
            });
        });
    }

    if (cartBtn) {
        cartBtn.addEventListener('click', () => {
            cartSidebar.classList.add('open');
            cartOverlay.classList.add('show');
        });
    }

    function closeCart() {
        if (cartSidebar) cartSidebar.classList.remove('open');
        if (cartOverlay) cartOverlay.classList.remove('show');
    }

    if (closeCartBtn) closeCartBtn.addEventListener('click', closeCart);
    if (cartOverlay) cartOverlay.addEventListener('click', closeCart);

    // Add to cart buttons
    const addToCartBtns = document.querySelectorAll('.add-to-cart-btn');
    addToCartBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            // Find parent product card
            const productCard = e.target.closest('.product-card');
            if (!productCard) return;

            const id = productCard.getAttribute('data-id');
            const name = productCard.getAttribute('data-name');
            const price = productCard.getAttribute('data-price');
            const image = productCard.getAttribute('data-image');

            // Find selected size
            const sizeInput = productCard.querySelector('input[type="radio"]:checked');
            if (!sizeInput) {
                alert("Please select a size before adding to cart!");
                return;
            }

            const size = sizeInput.value;

            // Add to cart
            cart.push({ id, name, price, image, size });
            updateCartUI();

            // Open cart
            cartSidebar.classList.add('open');
            cartOverlay.classList.add('show');
        });
    });

    if (checkoutBtn) {
        checkoutBtn.addEventListener('click', () => {
            if (cart.length === 0) {
                alert("Your cart is empty!");
                return;
            }

            if (!localStorage.getItem('meerayCurrentUser')) {
                alert("Please log in to proceed to checkout.");
                closeCart();
                loginModal.style.display = 'flex';
                loginFormContainer.classList.remove('hidden');
                signupFormContainer.classList.add('hidden');
            }
            else {
                // Save cart before checkout
                localStorage.setItem("meerayCart", JSON.stringify(cart));

                // Go to address page
                window.location.href = "address.html";
            }
        });
    }

    // Initial render
    updateCartUI();
});