import os

base_dir = r'c:\Users\dhrut\OneDrive\Desktop\meeray_website'

header_nav = '''    <header>
        <div class="header-main">
            <div class="search-container">
                <i class="fa-solid fa-magnifying-glass"></i><input type="text" placeholder="What are you looking for?">
            </div>
            <div class="logo">MEERAY ATELIER</div>
            <div class="header-icons">
                <span id="userInfoText">Guest</span>
                <i class="fa-regular fa-user" id="loginBtn" title="Login/Signup"></i>
                <div class="cart-icon-container" id="cartBtn" title="Cart">
                    <i class="fa-solid fa-bag-shopping"></i>
                    <span id="cartCount" class="cart-badge">0</span>
                </div>
                <span>IN (INR ₹)</span>
            </div>
        </div>
        <nav class="main-nav">
            <ul>
                <li><a href="index.html" id="nav-home">HOME</a></li>
                <li><a href="dresses.html" id="nav-dresses">DRESSES</a></li>
                <li><a href="co-ords.html" id="nav-coords">CO-ORDS</a></li>
                <li><a href="corsets.html" id="nav-corsets">CORSETS</a></li>
                <li><a href="indianwear.html" id="nav-indianwear">INDIAN WEAR</a></li>
                <li><a href="holiday.html" id="nav-holiday">HOLIDAY PICKS</a></li>
                <li><a href="shopall.html" id="nav-shopall">SHOP ALL</a></li>
            </ul>
        </nav>
    </header>'''

cart_html = '''
    <!-- Shopping Cart Sidebar -->
    <div id="cartSidebar" class="cart-sidebar">
        <div class="cart-header">
            <h2>Your Bag</h2>
            <span class="close-cart" id="closeCartBtn">&times;</span>
        </div>
        <div class="cart-items" id="cartItemsContainer">
            <!-- Cart items injected here -->
        </div>
        <div class="cart-footer">
            <div class="cart-total">
                <span>Total:</span>
                <span id="cartTotalPrice">Rs. 0</span>
            </div>
            <button class="checkout-btn" id="checkoutBtn">Proceed to Checkout</button>
        </div>
    </div>
    <div id="cartOverlay" class="cart-overlay"></div>
'''

head_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-8LSYRL9KDY"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
      gtag('config', 'G-8LSYRL9KDY');
    </script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Meeray Atelier</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="top-bar"><p>Upto 10% OFF on Prepaid Orders | Easy Returns</p></div>
'''

footer_content = '''
    <div id="loginModal" class="modal">
        <div class="modal-content">
            <span class="close-btn">&times;</span>
            <div id="loginForm" class="auth-form-container">
                <h2>Welcome Back</h2>
                <form id="actualLoginForm">
                    <input type="text" id="loginIdentifier" placeholder="Email or Phone Number" required>
                    <input type="password" id="loginPassword" placeholder="Password" required>
                    <button type="submit" class="auth-btn">LOG IN</button>
                </form>
                <p class="switch-auth">New to Meeray? <span id="switchToSignup">Sign Up</span></p>
            </div>
            <div id="signupForm" class="auth-form-container hidden">
                <h2>Create Account</h2>
                <form id="actualSignupForm">
                    <input type="text" id="signupName" placeholder="Full Name" required>
                    <input type="text" id="signupIdentifier" placeholder="Email or Phone" required>
                    <input type="password" id="signupPassword" placeholder="Password" required minlength="6">
                    <button type="submit" class="auth-btn">SIGN UP</button>
                </form>
                <p class="switch-auth">Already have an account? <span id="switchToLogin">Log In</span></p>
            </div>
        </div>
    </div>
''' + cart_html + '''
    <script src="script.js"></script>
    <script>
        const activeNav = document.getElementById('nav-{nav_id}');
        if(activeNav) activeNav.classList.add('active');
    </script>
</body>
</html>
'''

def gen_product(id, name, price, img_id):
    # Fixed image generation and added checked default size
    import urllib.parse
    safe_name = urllib.parse.quote(name)
    img_url = f'https://placehold.co/400x550/EAEAEA/333333?text={safe_name}'
    return f'''
            <div class="product-card" data-id="{id}" data-name="{name}" data-price="{price}" data-image="{img_url}">
                <div class="image-container">
                    <img src="{img_url}" alt="{name}">
                    <button class="add-to-cart-btn"><i class="fa-solid fa-bag-shopping"></i></button>
                </div>
                <div class="product-info">
                    <h3>{name}</h3>
                    <p class="price">Rs. {price:,}</p>
                    <div class="size-selector">
                        <label><input type="radio" name="size-{id}" value="S" checked> <span>S</span></label>
                        <label><input type="radio" name="size-{id}" value="M"> <span>M</span></label>
                        <label><input type="radio" name="size-{id}" value="L"> <span>L</span></label>
                        <label><input type="radio" name="size-{id}" value="XL"> <span>XL</span></label>
                    </div>
                </div>
            </div>
'''

products = {
    'dresses': [
        ('d1', 'Midnight Silk Wrap Dress', 5500, '1515347619362-e6fdfc62d4ce'),
        ('d2', 'Blush Chiffon Maxi', 4200, '1496747611176-843222e1e57c'),
        ('d3', 'Ivory Halter Midi Dress', 3800, '1539008835657-9e8e9680c956'),
        ('d4', 'Emerald Satin Slip Dress', 4600, '1572804013309-59a88b7e92f1'),
    ],
    'coords': [
        ('c1', 'Linen Breeze Co-ord Set', 4500, '1591369822095-e87a5814e4b4'),
        ('c2', 'Monochrome Power Suit', 6500, '1581044734584-eb8b408dc33f'),
        ('c3', 'Pastel Knit Separates', 5200, '1603344797033-f0f4f587d1df'),
        ('c4', 'Safari Resort Two-Piece', 4800, '1623609164059-71286b1c0ea6'),
    ],
    'corsets': [
        ('co1', 'Velvet Noir Corset', 2800, '1503341455253-b2e723bb3dbb'),
        ('co2', 'Vintage Lace Bustier', 3200, '1485231183945-fe8db1420d43'),
        ('co3', 'Scarlet Structured Top', 2500, '1520038419688-69cb9f3f4e24'),
        ('co4', 'Pearl Embellished Corset', 3600, '1512436991641-f62846465494'),
    ],
    'indianwear': [
        ('i1', 'Royal Blue Lehenga Choli', 12500, '1583391733958-d19f07c80525'),
        ('i2', 'Mint Green Anarkali Suit', 8500, '1509939223126-5a3d42bcda02'),
        ('i3', 'Gold Embroidered Saree', 14000, '1610034680879-1bf4529f52f3'),
        ('i4', 'Magenta Silk Sharara', 9800, '1604908176997-125f25cc6f3d'),
    ],
    'holiday': [
        ('h1', 'Tropical Print Maxi', 3500, '1522438823541-d077e0a978e1'),
        ('h2', 'White Crochet Cover-up', 2400, '1501196354995-c951910bc064'),
        ('h3', 'Sunset Orange Kaftan', 2900, '1516483638261-f4085b46e300'),
        ('h4', 'Ocean Blue Resort Set', 4100, '1495385794353-83cbde3d53fb'),
    ]
}

pages = {
    'index.html': { 'title': 'Home', 'nav_id': 'home', 'sections': [
        '<section class="hero"><img src="https://loremflickr.com/1400/500/fashion,clothing/all" alt="Banner" class="hero-img"><div class="hero-content"><h2>The Elegant Edit</h2><p>Discover the new season trends.</p><button class="shop-now-btn">Shop Now</button></div></section>',
        '<section class="hot-picks"><h2>Hot-picks!</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in [products['dresses'][0], products['coords'][0], products['corsets'][0], products['indianwear'][0]]]) + '</div></section>'
    ]},
    'dresses.html': { 'title': 'Dresses', 'nav_id': 'dresses', 'sections': [
        '<section class="hot-picks"><h2>All Dresses</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in products['dresses']]) + '</div></section>'
    ]},
    'co-ords.html': { 'title': 'Co-ords', 'nav_id': 'coords', 'sections': [
        '<section class="hot-picks"><h2>All Co-ords</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in products['coords']]) + '</div></section>'
    ]},
    'corsets.html': { 'title': 'Corsets', 'nav_id': 'corsets', 'sections': [
        '<section class="hot-picks"><h2>All Corsets</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in products['corsets']]) + '</div></section>'
    ]},
    'indianwear.html': { 'title': 'Indian Wear', 'nav_id': 'indianwear', 'sections': [
        '<section class="hot-picks"><h2>All Indian Wear</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in products['indianwear']]) + '</div></section>'
    ]},
    'holiday.html': { 'title': 'Holiday Picks', 'nav_id': 'holiday', 'sections': [
        '<section class="hot-picks"><h2>Holiday Picks</h2><div class="product-grid">' + ''.join([gen_product(*p) for p in products['holiday']]) + '</div></section>'
    ]},
    'shopall.html': { 'title': 'Shop All', 'nav_id': 'shopall', 'sections': [
        '<section class="hot-picks"><h2>Shop All Collection</h2><div class="product-grid">' + ''.join([gen_product(*p) for cat in products.values() for p in cat]) + '</div></section>'
    ]}
}

for filename, data in pages.items():
    filepath = os.path.join(base_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(head_content.replace('{title}', str(data['title'])))
        f.write(header_nav)
        for section in data['sections']:
            f.write(section)
        f.write(footer_content.replace('{nav_id}', str(data['nav_id'])))

print('HTML pages successfully regenerated.')