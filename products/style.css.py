
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f4f4f4;
    color: #333;
}

/* Header */
.header {
    background: #222;
    color: white;
    text-align: center;
    padding: 50px 20px;
}

.header h1 {
    font-size: 42px;
    margin-bottom: 15px;
}

.header p {
    font-size: 18px;
}

/* Main container */
.container {
    max-width: 1200px;
    margin: 40px auto;
    padding: 0 20px;
}

.section-title {
    text-align: center;
    font-size: 30px;
    margin-bottom: 35px;
}

/* Products */
.products {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 30px;
}

/* Product card */
.product-card {
    background: white;
    width: 300px;
    border-radius: 15px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    transition: 0.3s;
}

.product-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

/* Product image */
.product-image {
    width: 100%;
    height: 220px;
    object-fit: cover;
}

.no-image {
    height: 220px;
    display: flex;
    justify-content: center;
    align-items: center;
    background: #ddd;
    color: #666;
}

/* Product information */
.product-info {
    padding: 22px;
}

.product-info h3 {
    font-size: 22px;
    margin-bottom: 15px;
}

.description {
    color: #777;
    line-height: 1.6;
    margin-bottom: 15px;
}

.price {
    color: #008060;
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 18px;
}

/* Button */
.buy-button {
    width: 100%;
    padding: 12px;
    background: #222;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 16px;
    cursor: pointer;
    transition: 0.3s;
}

.buy-button:hover {
    background: #008060;
}

/* Footer */
footer {
    background: #222;
    color: white;
    text-align: center;
    padding: 25px;
    margin-top: 50px;
}

/* Mobile */
@media (max-width: 600px) {
    .header h1 {
        font-size: 32px;
    }

    .products {
        padding: 10px;
    }

    .product-card {
        width: 100%;
    }
}
